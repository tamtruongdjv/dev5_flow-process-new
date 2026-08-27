# Logic "content group" — ticket goc duoc release (Prod Release = Yes) co the da bi tach ra lam
# truoc thanh nhieu ticket con (tieu de kieu "... mot phan vao thang X"), roi relate lai voi ticket
# goc. Cycle time THUC SU cua noi dung phai tinh tu ngay bat dau lam ticket con DAU TIEN cho toi
# ngay ticket GOC hoan thanh -- khong phai chi tinh rieng ticket goc (se bi thieu thoi gian da lam
# truoc do o cac ticket con).
#
# File nay CHI xu ly logic gom nhom + tinh cycle time gop, dung lai cac ham thuan tuy trong
# cycle-time-calc.ps1 (Get-TicketCycleTime, Get-BusinessDaysBetween...). Phai dot-source
# cycle-time-calc.ps1 TRUOC khi dung file nay.
#
# Input van la generic (object PowerShell), KHONG goi Redmine/MCP truc tiep o day -- xem TODO
# trong scripts/cycle-time-report.ps1 cho phan lay du lieu that (search_issues custom field 131
# "Prod Release" + 86 "Team phu trach" + fixed_version_id, roi get_issue -include relations).

function Test-PartialReleaseTitle {
    <#
        Kiem tra tieu de ticket co khop mau "ticket bi tach theo thang" khong, tra ve ca thang duoc
        nhac toi. TriggerPatterns la mang regex CO THE CAU HINH.

        Mac dinh khop tag tieng Nhat THAT quan sat duoc tren du lieu Redmine Dr.JOY (xac nhan voi
        user 2026-08-27, KHONG phai cau tieng Viet nhu mo ta ban dau -- do chi la dien giai/dich
        nghia cua user, tag that trong Redmine la:
          - Ticket goc (Prod Release = Yes): "[N]月一部実装" (vd "【7月一部実装】" = "thang 7 -
            trien khai mot phan")
          - Ticket con (tach ra lam truoc):    "[N]月事前開発" (vd "【7月事前開発】" = "thang 7 -
            phat trien truoc")
        Neu team doi cach dat tag, sua danh sach nay qua -TriggerPatterns, KHONG doan them pattern
        moi vao code.
    #>
    param(
        [string]$Subject,
        [string[]]$TriggerPatterns = @(
            '(?i)0?(\d{1,2})\s*月\s*一部実装',
            '(?i)0?(\d{1,2})\s*月\s*事前開発'
        )
    )
    if (-not $Subject) {
        return [pscustomobject]@{ is_match = $false; month = $null; matched_pattern = $null }
    }
    foreach ($pattern in $TriggerPatterns) {
        $m = [regex]::Match($Subject, $pattern)
        if ($m.Success) {
            return [pscustomobject]@{ is_match = $true; month = [int]$m.Groups[1].Value; matched_pattern = $pattern }
        }
    }
    return [pscustomobject]@{ is_match = $false; month = $null; matched_pattern = $null }
}

function Resolve-CycleTimeContentGroup {
    <#
        Nhan 1 ticket goc (da co san field .related = mang cac ticket duoc relate, CUNG SCHEMA voi
        ticket thuong -- id/subject/status_history/sprint/assigned_to/tracker; da duoc loc dung
        Team=Dev05 tu truoc khi truyen vao day, ham nay KHONG tu loc team). Neu tieu de ticket goc
        khong khop mau "mot phan vao thang X" thi coi la khong bi tach -- group chi co minh no.
        Neu khop, loc trong .related nhung ticket co tieu de CUNG khop mau do -- do la cac ticket
        con duoc tach ra lam truoc.
    #>
    param(
        [Parameter(Mandatory)]$RootTicket,
        [string[]]$TriggerPatterns
    )
    $matchArgs = @{ Subject = $RootTicket.subject }
    if ($TriggerPatterns) { $matchArgs.TriggerPatterns = $TriggerPatterns }
    $rootMatch = Test-PartialReleaseTitle @matchArgs

    if (-not $rootMatch.is_match) {
        return [pscustomobject]@{ root = $RootTicket; sub_tickets = @(); is_split = $false; root_month = $null }
    }

    $subTickets = @($RootTicket.related | Where-Object {
        $subArgs = @{ Subject = $_.subject }
        if ($TriggerPatterns) { $subArgs.TriggerPatterns = $TriggerPatterns }
        (Test-PartialReleaseTitle @subArgs).is_match
    })

    return [pscustomobject]@{
        root = $RootTicket; sub_tickets = $subTickets; is_split = $true; root_month = $rootMatch.month
    }
}

function Get-LatestLogDate {
    <#
        Moc thoi gian MUON NHAT trong 1 danh sach time entry (spent time log cua Redmine).
        Input: mang object co thuoc tinh .spent_on (chuoi ngay "yyyy-MM-dd" hoac datetime), hoac
        mang chuoi ngay thuan -- ham tu nhan dien. Tra ve $null neu mang rong (khong co log nao).
    #>
    param([object[]]$TimeEntries)
    if (-not $TimeEntries -or $TimeEntries.Count -eq 0) { return $null }
    $dates = @($TimeEntries | ForEach-Object {
        if ($_.spent_on) { [datetime]$_.spent_on } else { [datetime]$_ }
    })
    if ($dates.Count -eq 0) { return $null }
    return ($dates | Sort-Object -Descending | Select-Object -First 1)
}

function Get-EarliestLogDate {
    <#
        Doi xung voi Get-LatestLogDate -- moc thoi gian SOM NHAT trong 1 danh sach time entry.
        Dung cho dinh nghia "ngay bat dau" = lan dau tien co log time thuc te (thay vi dua vao
        status ticket), vd chi tinh entry cua nhanh CodingPhase/Test va nguoi log co vai tro
        Dev/Test cu the -- xem reference.md muc "Moc bat dau (start date)" de biet cach loc truoc
        khi goi ham nay (ham nay chi tinh MIN thuan tuy, khong tu loc gi ca).
    #>
    param([object[]]$TimeEntries)
    if (-not $TimeEntries -or $TimeEntries.Count -eq 0) { return $null }
    $dates = @($TimeEntries | ForEach-Object {
        if ($_.spent_on) { [datetime]$_.spent_on } else { [datetime]$_ }
    })
    if ($dates.Count -eq 0) { return $null }
    return ($dates | Sort-Object | Select-Object -First 1)
}

function Get-GroupCycleTime {
    <#
        Cycle time cho 1 content group (output cua Resolve-CycleTimeContentGroup). Ca moc bat dau
        lan ket thuc deu chon duoc qua -StartMode/-EndMode -- 2 truc doc lap nhau.

        -StartMode:
          'Status'        (mac dinh, tuong thich nguoc) -- moc "bat dau lam" SOM NHAT trong status
                          history (StartStatuses, vd "In Progress") cua ca ticket goc lan sub.
          'CodingTestLog' -- moc log time (spent_on) SOM NHAT trong -StartTimeEntries (nguoi goi
                          da tu fetch + loc san: chi ticket con/chau thuoc nhanh "CodingPhase"
                          hoac "Test" cua ca root lan sub -- KHONG tinh nhanh "BA・ITCom" -- va chi
                          entry do member co vai tro Dev/Test log, vd ten chua "Te"/"ty"/"ja").
                          Ly do: status "In Progress" co the doi som hon nhieu so voi luc thuc su
                          bat tay vao code/test (da thay lech toi 13 ngay o thuc te), nen dung log
                          time that lam chuan xac hon (theo yeu cau user 2026-08-28).

        -EndMode:
          'Status'      (mac dinh, tuong thich nguoc) -- moc "hoan thanh" cua RIENG ticket goc
                        (status vao EndStatuses, vd Released/Closed).
          'LastTimeLog' -- moc log time (spent_on) MUON NHAT trong -TimeEntries (nguoi goi da tu
                        fetch: toan bo cay con/chau, KHONG gioi han nhanh, cua ca root lan sub) --
                        KHONG dung ngay release lam moc ket thuc (theo yeu cau user 2026-08-27).

        Ca -StartTimeEntries/-TimeEntries deu la mang object co .spent_on, nguoi goi TU fetch +
        loc truoc -- ham nay KHONG tu goi Redmine.

        Tra ve object cung "hinh dang" voi ket qua cua Get-TicketCycleTime (co .cycle_time/.sprint/
        .assigned_to/.tracker) de dung lai truc tiep voi Group-CycleTimeBy / Get-CycleTimeHistogram /
        Compare-CycleTimeSprints ma khong can sua cac ham do.
    #>
    param(
        [Parameter(Mandatory)]$Group,
        [string[]]$StartStatuses = @('In Progress', 'Doing'),
        [string[]]$EndStatuses = @('Closed', 'Resolved', 'Done'),
        [string[]]$HolidayDates = @(),
        [ValidateSet('BusinessDays', 'CalendarDays')][string]$Unit = 'BusinessDays',
        [ValidateSet('Status', 'CodingTestLog')][string]$StartMode = 'Status',
        [ValidateSet('Status', 'LastTimeLog')][string]$EndMode = 'Status',
        [object[]]$StartTimeEntries,
        [object[]]$TimeEntries
    )

    $subIds = @($Group.sub_tickets | ForEach-Object { $_.id })
    $commonFields = @{
        root_id = $Group.root.id; unit = $Unit
        sprint = $Group.root.sprint; assigned_to = $Group.root.assigned_to; tracker = $Group.root.tracker
        is_split = $Group.is_split; sub_ticket_ids = $subIds; sub_ticket_count = $subIds.Count
    }

    # --- Moc bat dau ---
    if ($StartMode -eq 'CodingTestLog') {
        $earliestStart = Get-EarliestLogDate -TimeEntries $StartTimeEntries
        $startSkipReason = 'no_start_time_entries'
    } else {
        $allTickets = @($Group.root) + @($Group.sub_tickets)
        $allStarts = @($allTickets | ForEach-Object {
            $r = Get-TicketCycleTime -Ticket $_ -StartStatuses $StartStatuses -EndStatuses $EndStatuses `
                -HolidayDates $HolidayDates -Unit $Unit
            if ($r.started_at) { [datetime]$r.started_at }
        })
        $earliestStart = if ($allStarts.Count -gt 0) { ($allStarts | Sort-Object)[0] } else { $null }
        $startSkipReason = 'no_start_status_in_group'
    }

    # --- Moc ket thuc ---
    if ($EndMode -eq 'LastTimeLog') {
        $endTime = Get-LatestLogDate -TimeEntries $TimeEntries
        $endSkipReason = 'no_time_entries'
    } else {
        $rootResult = Get-TicketCycleTime -Ticket $Group.root -StartStatuses $StartStatuses -EndStatuses $EndStatuses `
            -HolidayDates $HolidayDates -Unit $Unit
        $endTime = if ($rootResult.ended_at) { [datetime]$rootResult.ended_at } else { $null }
        $endSkipReason = 'root_not_done_yet'
    }

    if (-not $endTime) {
        return [pscustomobject]($commonFields + @{
            id = $Group.root.id; cycle_time = $null; skip_reason = $endSkipReason
            started_at = $null; ended_at = $null
        })
    }
    if (-not $earliestStart) {
        return [pscustomobject]($commonFields + @{
            id = $Group.root.id; cycle_time = $null; skip_reason = $startSkipReason
            started_at = $null; ended_at = $endTime
        })
    }

    $value = if ($Unit -eq 'BusinessDays') {
        Get-BusinessDaysBetween -Start $earliestStart -End $endTime -HolidayDates $HolidayDates
    } else {
        Get-CalendarDaysBetween -Start $earliestStart -End $endTime
    }

    return [pscustomobject]($commonFields + @{
        id = $Group.root.id; cycle_time = $value; skip_reason = $null
        started_at = $earliestStart; ended_at = $endTime
    })
}

function Invoke-CycleTimeGroupAnalysis {
    <#
        Ban tuong duong Invoke-CycleTimeAnalysis nhung don vi tinh la 1 CONTENT GROUP (ticket goc +
        ticket con da tach), khong phai 1 ticket rieng le. Nhan mang ticket GOC (moi ticket da co
        san .related), tu resolve group cho tung cai roi gop thanh cung 1 bao cao (by_sprint/
        by_member/by_tracker/histogram/sprint_comparison) giong Invoke-CycleTimeAnalysis.
    #>
    param(
        [Parameter(Mandatory)][object[]]$RootTickets,
        [string[]]$TriggerPatterns,
        [string[]]$StartStatuses = @('In Progress', 'Doing'),
        [string[]]$EndStatuses = @('Closed', 'Resolved', 'Done'),
        [string[]]$HolidayDates = @(),
        [ValidateSet('BusinessDays', 'CalendarDays')][string]$Unit = 'BusinessDays',
        [double[]]$HistogramBinEdges = @(1, 2, 3, 5, 8, 13),
        [string[]]$SprintOrder = @(),
        [ValidateSet('Status', 'CodingTestLog')][string]$StartMode = 'Status',
        [ValidateSet('Status', 'LastTimeLog')][string]$EndMode = 'Status',
        [System.Collections.IDictionary]$StartTimeEntriesByRootId,
        [System.Collections.IDictionary]$TimeEntriesByRootId
    )

    $groups = @($RootTickets | ForEach-Object {
        $groupArgs = @{ RootTicket = $_ }
        if ($TriggerPatterns) { $groupArgs.TriggerPatterns = $TriggerPatterns }
        Resolve-CycleTimeContentGroup @groupArgs
    })

    $results = @($groups | ForEach-Object {
        $gArgs = @{
            Group = $_; StartStatuses = $StartStatuses; EndStatuses = $EndStatuses
            HolidayDates = $HolidayDates; Unit = $Unit; StartMode = $StartMode; EndMode = $EndMode
        }
        if ($StartMode -eq 'CodingTestLog') {
            $gArgs.StartTimeEntries = if ($StartTimeEntriesByRootId -and $StartTimeEntriesByRootId.Contains([string]$_.root.id)) {
                $StartTimeEntriesByRootId[[string]$_.root.id]
            } else { @() }
        }
        if ($EndMode -eq 'LastTimeLog') {
            $gArgs.TimeEntries = if ($TimeEntriesByRootId -and $TimeEntriesByRootId.Contains([string]$_.root.id)) {
                $TimeEntriesByRootId[[string]$_.root.id]
            } else { @() }
        }
        Get-GroupCycleTime @gArgs
    })

    $done = @($results | Where-Object { $null -ne $_.cycle_time })
    $skippedRootNotDone = @($results | Where-Object { $_.skip_reason -eq 'root_not_done_yet' })
    $skippedNoStart = @($results | Where-Object { $_.skip_reason -eq 'no_start_status_in_group' })
    $skippedNoTimeEntries = @($results | Where-Object { $_.skip_reason -eq 'no_time_entries' })
    $skippedNoStartTimeEntries = @($results | Where-Object { $_.skip_reason -eq 'no_start_time_entries' })
    $splitGroups = @($results | Where-Object { $_.is_split })

    $bySprint = Group-CycleTimeBy -Results $done -GroupField 'sprint'
    $byMember = Group-CycleTimeBy -Results $done -GroupField 'assigned_to'
    $byTracker = Group-CycleTimeBy -Results $done -GroupField 'tracker'
    $histogram = Get-CycleTimeHistogram -Values ($done | ForEach-Object { [double]$_.cycle_time }) -BinEdges $HistogramBinEdges

    $order = if ($SprintOrder.Count -gt 0) { $SprintOrder } else { @($bySprint.Keys) }
    $sprintComparison = Compare-CycleTimeSprints -SprintStats $bySprint -SprintOrder $order

    return [pscustomobject]@{
        unit              = $Unit
        overall           = Get-CycleTimeStats -Values ($done | ForEach-Object { [double]$_.cycle_time })
        by_sprint         = $bySprint
        by_member         = $byMember
        by_tracker        = $byTracker
        histogram         = $histogram
        sprint_comparison = $sprintComparison
        groups            = $results
        split_group_count = $splitGroups.Count
        skipped           = [pscustomobject]@{
            root_not_done_yet     = $skippedRootNotDone.Count
            no_start_status_group = $skippedNoStart.Count
            no_time_entries       = $skippedNoTimeEntries.Count
            no_start_time_entries = $skippedNoStartTimeEntries.Count
        }
    }
}
