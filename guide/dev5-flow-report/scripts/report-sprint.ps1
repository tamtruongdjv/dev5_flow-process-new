# Bao cao trang thai pipeline BA->Dev->Test cho TOAN BO ticket trong 1 sprint,
# doc truc tiep repo dr-joy/dev5-flow-process (khong doan - lay dung folder ticket
# dang thuc su nam trong sprint do), doi chieu them Redmine (subject/status/PIC/due).
#
# Vi repo hien chi tao .gitkeep luc scaffold, "stage da xong" = ton tai dung file
# requirements.md / investigation.md / testcases.md ben canh .gitkeep (khong xet
# noi dung file co day du hay khong - gioi han bao cao, neu can chi tiet hon thi
# doc them noi dung tung file).

param(
    [Parameter(Mandatory = $true)][string]$Sprint,
    [string]$Owner = 'dr-joy',
    [string]$Repo = 'dev5-flow-process',
    [switch]$NoRedmine,
    [switch]$NoBugSummary,
    [switch]$CheckQuality,
    [switch]$GroupByEpic,
    [double]$ReworkThresholdPercent = 10,
    [string]$Project = 'drjoy_vn',
    [string]$Team = 'DEV05',
    [int]$TeamFieldId = 86,
    [int]$StaleBusinessDays = 2,
    [string]$OutFile
)

. "$PSScriptRoot\lib\dev5-flow-git-report.ps1"

if (-not $NoRedmine) {
    . "C:/Users/tam.truong/Desktop/drjoy/redmine-kit/scripts/lib/redmine-client.ps1"
    . "$PSScriptRoot\lib\dev5-flow-bug-summary.ps1"
    $cfg = Get-RedmineKitConfig
    $headers = Get-RedmineHeaders -Config $cfg
}

$ticketFolders = Get-Dev5GhFolderChildren -Owner $Owner -Repo $Repo -Path $Sprint |
    Where-Object { $_.type -eq 'dir' } |
    Sort-Object { [int]$_.name }

if (-not $ticketFolders -or $ticketFolders.Count -eq 0) {
    Write-Warning "Khong tim thay ticket nao trong '$Sprint/' (repo $Owner/$Repo) - kiem tra lai ten sprint (dung ten version Redmine, vd 260821), hoac sprint chua duoc scaffold (chay dev5-flow-scaffold truoc)."
    return
}

Write-Host "Sprint '$Sprint': $($ticketFolders.Count) ticket co folder trong $Owner/$Repo. Dang doc trang thai tung ticket..."

$rows = @()
foreach ($folder in $ticketFolders) {
    $ticketId = $folder.name
    $stage = Get-Dev5TicketStage -Owner $Owner -Repo $Repo -TicketPath $folder.path

    $row = [ordered]@{
        Ticket        = $ticketId
        BA            = $stage.BA
        Dev           = $stage.Dev
        Test          = $stage.Test
        TrangThai     = $stage.Overall
        Subject       = ''
        RedmineStatus = ''
        AssignedTo    = ''
        DueDate       = ''
    }

    if (-not $NoRedmine) {
        try {
            $issue = (Invoke-RedmineGet -Config $cfg -Headers $headers -Path "/issues/$ticketId.json").issue
            if ($issue) {
                $row.Subject       = $issue.subject
                $row.RedmineStatus = $issue.status.name
                $row.AssignedTo    = $(if ($issue.assigned_to) { $issue.assigned_to.name } else { '(chua gan)' })
                $row.DueDate       = $(if ($issue.due_date) { $issue.due_date } else { '' })
            }
        } catch {
            $row.Subject = '(khong tra duoc tren Redmine)'
        }
    }

    $rows += [PSCustomObject]$row
}

$qualityRows = @()
if ($CheckQuality) {
    if ($NoRedmine) {
        Write-Warning "-CheckQuality can Redmine API, bo qua vi da truyen -NoRedmine."
    } else {
        . "C:/Users/tam.truong/Desktop/drjoy/redmine-kit/scripts/lib/get-time-entries.ps1"
        . "$PSScriptRoot\lib\dev5-flow-quality.ps1"
        $epicNote = if ($GroupByEpic) { " (gop theo EpicID neu co - LUU Y: ticket cung Epic co the thuoc sprint khac, so lieu tung dong co the tinh chung ca phan viec ngoai sprint nay)" } else { "" }
        Write-Host ""
        Write-Host "Dang tinh rework ratio cho tung ticket ($($ticketFolders.Count) ticket, moi ticket duyet toan bo subtask$epicNote - co the mat vai phut)..."
        foreach ($folder in $ticketFolders) {
            $ticketId = [int]$folder.name
            $q = Get-Dev5TicketQuality -Config $cfg -Headers $headers -TicketId $ticketId -ReworkThresholdPercent $ReworkThresholdPercent -GroupByEpic:$GroupByEpic
            if ($q.Available) {
                $qualityRows += [PSCustomObject]@{
                    Ticket             = $ticketId
                    GroupTicketIds     = $(if ($q.GroupedByEpic -and $q.GroupTicketIds.Count -gt 1) { ($q.GroupTicketIds | ForEach-Object { "#$_" }) -join ', ' } else { '' })
                    TotalHours         = $q.TotalHours
                    ReworkHours        = $q.ReworkHours
                    ReworkRatioPercent = $q.ReworkRatioPercent
                    OverThreshold      = $q.OverThreshold
                    BugCount           = $q.BugCount
                }
            } else {
                Write-Warning "  #${ticketId}: bo qua quality check - $($q.Reason)"
            }
        }
    }
}

$doneCount = ($rows | Where-Object TrangThai -eq 'Hoan tat').Count
$startedCount = ($rows | Where-Object TrangThai -eq 'Dang lam').Count
$notStartedCount = ($rows | Where-Object TrangThai -eq 'Chua bat dau').Count

$rows | Format-Table -AutoSize

Write-Host ""
Write-Host "Tong: $($rows.Count) ticket | Hoan tat: $doneCount | Dang lam: $startedCount | Chua bat dau: $notStartedCount"

$bugSummary = $null
if (-not $NoRedmine -and -not $NoBugSummary) {
    $bugSummary = Get-Dev5SprintBugSummary -Config $cfg -Headers $headers -Project $Project -Sprint $Sprint -Team $Team -TeamFieldId $TeamFieldId -StaleBusinessDays $StaleBusinessDays
    Write-Host ""
    if ($bugSummary.Available) {
        Write-Host "Bug ($Team, log $($bugSummary.PeriodStart) -> $($bugSummary.PeriodEnd)):"
        foreach ($g in $bugSummary.Groups.Keys) {
            $s = $bugSummary.Groups[$g]
            Write-Host "  $g : log moi $($s.LogMoi), dang ton (chua dong) $($s.DangTon)"
        }
        if ($bugSummary.UnclassifiedCount -gt 0) {
            Write-Host "  (Bug tracker khac, khong khop BugFruit/BugDev/BugStg: $($bugSummary.UnclassifiedCount) - khong tinh vao bang tren)"
        }
        if ($bugSummary.StaleBugs.Count -gt 0) {
            Write-Host ""
            Write-Host "CANH BAO: $($bugSummary.StaleBugs.Count) bug da qua $StaleBusinessDays ngay lam viec (khong tinh T7/CN) ma chua Closed/Resolved:" -ForegroundColor Yellow
            foreach ($b in $bugSummary.StaleBugs) {
                Write-Host "  - [$($b.Group)] #$($b.IssueId) ($($b.Status), $($b.BusinessDays) ngay lam viec, log $($b.CreatedOn)): $($b.Subject)" -ForegroundColor Yellow
            }
        }
    } else {
        Write-Warning "Bo qua bug summary: $($bugSummary.Reason)"
    }
}

if ($qualityRows.Count -gt 0) {
    $sortedQuality = $qualityRows | Sort-Object ReworkRatioPercent -Descending
    $overThreshold = @($sortedQuality | Where-Object OverThreshold)
    Write-Host ""
    Write-Host "Chat luong / Rework theo ticket (nguong $ReworkThresholdPercent%):"
    $sortedQuality | Format-Table -AutoSize
    if ($overThreshold.Count -gt 0) {
        Write-Host ""
        Write-Host "CANH BAO: $($overThreshold.Count) ticket vuot nguong rework $ReworkThresholdPercent%:" -ForegroundColor Yellow
        foreach ($r in $overThreshold) {
            Write-Host "  - #$($r.Ticket): rework $($r.ReworkRatioPercent)% ($($r.ReworkHours)h / $($r.TotalHours)h), $($r.BugCount) bug" -ForegroundColor Yellow
        }
    }
}

if (-not $OutFile) {
    $reportDir = Join-Path $PSScriptRoot "..\data\reports"
    New-Item -ItemType Directory -Force -Path $reportDir | Out-Null
    $OutFile = Join-Path $reportDir "$Sprint.md"
}

$md = New-Object System.Text.StringBuilder
[void]$md.AppendLine("# Bao cao pipeline BA->Dev->Test - Sprint $Sprint")
[void]$md.AppendLine("")
[void]$md.AppendLine("Nguon: repo GitHub ``$Owner/$Repo`` (thu muc ``$Sprint/``)$(if (-not $NoRedmine) { ', doi chieu Redmine' })")
[void]$md.AppendLine("")
[void]$md.AppendLine("Tong: $($rows.Count) ticket | Hoan tat: $doneCount | Dang lam: $startedCount | Chua bat dau: $notStartedCount")
[void]$md.AppendLine("")
[void]$md.AppendLine("| Ticket | BA | Dev | Test | Trang thai | Subject | Redmine Status | Assigned To | Due Date |")
[void]$md.AppendLine("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
foreach ($r in $rows) {
    $subject = $r.Subject -replace '\|', '\|'
    [void]$md.AppendLine("| #$($r.Ticket) | $($r.BA) | $($r.Dev) | $($r.Test) | $($r.TrangThai) | $subject | $($r.RedmineStatus) | $($r.AssignedTo) | $($r.DueDate) |")
}

if ($bugSummary) {
    [void]$md.AppendLine("")
    [void]$md.AppendLine("## Bug moi truong test (BugFruit/BugDev/BugStg)")
    [void]$md.AppendLine("")
    if ($bugSummary.Available) {
        [void]$md.AppendLine("Team: $Team | Log trong khoang: $($bugSummary.PeriodStart) -> $($bugSummary.PeriodEnd)")
        [void]$md.AppendLine("")
        [void]$md.AppendLine("| Nhom | Log moi | Dang ton (chua dong) | Issue IDs |")
        [void]$md.AppendLine("| --- | --- | --- | --- |")
        foreach ($g in $bugSummary.Groups.Keys) {
            $s = $bugSummary.Groups[$g]
            [void]$md.AppendLine("| $g | $($s.LogMoi) | $($s.DangTon) | $($s.IssueIds) |")
        }
        if ($bugSummary.UnclassifiedCount -gt 0) {
            [void]$md.AppendLine("")
            [void]$md.AppendLine("_Bug tracker khac cung trong khoang thoi gian nhung khong khop BugFruit/BugDev/BugStg: $($bugSummary.UnclassifiedCount) - khong tinh vao bang tren._")
        }
        if ($bugSummary.StaleBugs.Count -gt 0) {
            [void]$md.AppendLine("")
            [void]$md.AppendLine("### CANH BAO: bug qua $($bugSummary.StaleBusinessDays) ngay lam viec chua Closed/Resolved")
            [void]$md.AppendLine("")
            [void]$md.AppendLine("| Nhom | Ticket | Status | Ngay lam viec da qua | Log ngay | Subject |")
            [void]$md.AppendLine("| --- | --- | --- | --- | --- | --- |")
            foreach ($b in $bugSummary.StaleBugs) {
                $bSubject = $b.Subject -replace '\|', '\|'
                [void]$md.AppendLine("| $($b.Group) | [#$($b.IssueId)]($($b.Url)) | $($b.Status) | $($b.BusinessDays) | $($b.CreatedOn) | $bSubject |")
            }
        }
    } else {
        [void]$md.AppendLine("_Khong lay duoc: $($bugSummary.Reason)_")
    }
}

if ($qualityRows.Count -gt 0) {
    $sortedQuality = $qualityRows | Sort-Object ReworkRatioPercent -Descending
    $overThreshold = @($sortedQuality | Where-Object OverThreshold)
    [void]$md.AppendLine("")
    [void]$md.AppendLine("## Chat luong / Hieu suat (Rework) theo ticket")
    [void]$md.AppendLine("")
    [void]$md.AppendLine("Rework Ratio = gio activity 'Bug Fix' / tong gio da log tren toan bo cay subtask cua ticket (de quy nhieu cap).$(if ($GroupByEpic) { ' Gop theo EpicID khi ticket co field nay - xem cot Gop Epic.' }) Nguong: $ReworkThresholdPercent%.")
    [void]$md.AppendLine("")
    if ($GroupByEpic) {
        [void]$md.AppendLine("| Ticket | Gop Epic | Tong gio | Rework (gio) | Rework % | So bug | Vuot nguong |")
        [void]$md.AppendLine("| --- | --- | --- | --- | --- | --- | --- |")
        foreach ($r in $sortedQuality) {
            [void]$md.AppendLine("| #$($r.Ticket) | $($r.GroupTicketIds) | $($r.TotalHours)h | $($r.ReworkHours)h | $($r.ReworkRatioPercent)% | $($r.BugCount) | $(if ($r.OverThreshold) { 'CO' } else { '' }) |")
        }
    } else {
        [void]$md.AppendLine("| Ticket | Tong gio | Rework (gio) | Rework % | So bug | Vuot nguong |")
        [void]$md.AppendLine("| --- | --- | --- | --- | --- | --- |")
        foreach ($r in $sortedQuality) {
            [void]$md.AppendLine("| #$($r.Ticket) | $($r.TotalHours)h | $($r.ReworkHours)h | $($r.ReworkRatioPercent)% | $($r.BugCount) | $(if ($r.OverThreshold) { 'CO' } else { '' }) |")
        }
    }
    if ($overThreshold.Count -gt 0) {
        [void]$md.AppendLine("")
        [void]$md.AppendLine("### CANH BAO: $($overThreshold.Count) ticket vuot nguong rework $ReworkThresholdPercent%")
        [void]$md.AppendLine("")
        [void]$md.AppendLine("Nen doi chieu RCA (Primary Cause / Summary Reason) cho cac ticket nay truoc khi coi la da dong ho so du lieu chat luong release.")
    }
}

Set-Content -Path $OutFile -Value $md.ToString() -Encoding utf8
Write-Host ""
Write-Host "Da ghi bao cao: $OutFile"
