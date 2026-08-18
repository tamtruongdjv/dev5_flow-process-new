# Tong hop bug BugFruit/BugDev/BugStg (moi truong test truoc release, phan loai qua subject -
# giong logic dung chung trong redmine-kit/scripts/lib/classify-issue.ps1) cho 1 sprint,
# theo team. KHONG gan bug vao tung ticket feature - Redmine khong luu quan he do, nen day la
# so lieu TONG cua ca sprint, hien thi rieng ben duoi bang ticket trong report-sprint.ps1.
#
# Dinh nghia (theo xac nhan user 2026-08-18):
#   - "Log moi trong sprint" = created_on nam trong [version.start_date, version.due_date]
#   - "Dang ton (chua dong)" = trong so bug log moi do, status khong phai trang thai is_closed
#     (tra qua /issue_statuses.json - khong doan theo ten status)
#   - "Canh bao qua han" (them 2026-08-18): trong so bug dang ton, bug nao da qua
#     -StaleBusinessDays (mac dinh 2) NGAY LAM VIEC (khong tinh Thu 7/Chu nhat) ke tu
#     created_on ma van chua Closed va cung chua Resolved -> liet ke rieng, canh bao ro
#     trong report (khong chi dem so, phai neu ID/subject de nguoi doc biet xu ly cai nao).

function Resolve-Dev5SprintWindow {
    # Redmine version KHONG co start_date (field luon null tren instance nay) - phai tu suy
    # nhu quy uoc dung chung trong estimate-report: start = due_date cua version lien truoc
    # (theo due_date, trong cung project) + 1 ngay; end = due_date cua chinh version nay.
    # Version dau tien khong co "lien truoc" -> khong tu doan, tra $null va bao ly do.
    param(
        [Parameter(Mandatory = $true)][hashtable]$Config,
        [Parameter(Mandatory = $true)][hashtable]$Headers,
        [Parameter(Mandatory = $true)][string]$Project,
        [Parameter(Mandatory = $true)][string]$VersionName
    )
    $all = (Invoke-RedmineGet -Config $Config -Headers $Headers -Path "/projects/$Project/versions.json").versions |
        Where-Object { $_.due_date } | Sort-Object { [datetime]$_.due_date }
    $index = -1
    for ($i = 0; $i -lt $all.Count; $i++) {
        if ($all[$i].name -eq $VersionName) { $index = $i; break }
    }
    if ($index -lt 0) {
        return [PSCustomObject]@{ Found = $false; Reason = "Khong tim thay version '$VersionName' (co due_date) trong project '$Project'." }
    }
    if ($index -eq 0) {
        return [PSCustomObject]@{ Found = $false; Reason = "Version '$VersionName' la version co due_date som nhat trong project - khong co version lien truoc de suy start_date, khong tu doan." }
    }
    $prev = $all[$index - 1]
    $current = $all[$index]
    $start = ([datetime]$prev.due_date).AddDays(1)
    $end = [datetime]$current.due_date
    return [PSCustomObject]@{ Found = $true; StartDate = $start; EndDate = $end; PrevVersionName = $prev.name }
}

function Get-Dev5BusinessDaysElapsed {
    # Dem so ngay lam viec (Thu 2 - Thu 6) tu $From (khong tinh chinh ngay $From) den $To
    # (co tinh $To neu la ngay lam viec). Dung de xac dinh bug "da log qua N ngay lam viec".
    param(
        [Parameter(Mandatory = $true)][datetime]$From,
        [Parameter(Mandatory = $true)][datetime]$To
    )
    $from = $From.Date
    $to = $To.Date
    if ($to -le $from) { return 0 }
    $count = 0
    $d = $from.AddDays(1)
    while ($d -le $to) {
        if ($d.DayOfWeek -ne [DayOfWeek]::Saturday -and $d.DayOfWeek -ne [DayOfWeek]::Sunday) {
            $count++
        }
        $d = $d.AddDays(1)
    }
    return $count
}

function Get-Dev5BugEnvGroup {
    # Phan loai theo subject - dung chung 1 quy uoc voi classify-issue.ps1 (Get-RedmineIssueClass):
    # subject chua "BugFruit"/"BugDev"/"BugStg" (khong phan biet hoa thuong).
    param([string]$Subject)
    if ($Subject -match 'BugFruit') { return 'BugFruit' }
    if ($Subject -match 'BugDev')   { return 'BugDev' }
    if ($Subject -match 'BugStg')   { return 'BugStg' }
    return $null
}

function Get-Dev5SprintBugSummary {
    param(
        [Parameter(Mandatory = $true)][hashtable]$Config,
        [Parameter(Mandatory = $true)][hashtable]$Headers,
        [Parameter(Mandatory = $true)][string]$Project,
        [Parameter(Mandatory = $true)][string]$Sprint,
        [string]$Team = 'DEV05',
        [int]$TeamFieldId = 86,
        [int]$StaleBusinessDays = 2
    )
    $window = Resolve-Dev5SprintWindow -Config $Config -Headers $Headers -Project $Project -VersionName $Sprint
    if (-not $window.Found) {
        return [PSCustomObject]@{ Available = $false; Reason = $window.Reason }
    }

    $startDate = $window.StartDate
    $endDate = $window.EndDate

    $bugTracker = (Invoke-RedmineGet -Config $Config -Headers $Headers -Path '/trackers.json').trackers |
        Where-Object { $_.name -ieq 'Bug' } | Select-Object -First 1
    if (-not $bugTracker) {
        return [PSCustomObject]@{ Available = $false; Reason = 'Khong tim thay tracker Bug tren Redmine.' }
    }

    $statusMap = @{}
    foreach ($s in (Invoke-RedmineGet -Config $Config -Headers $Headers -Path '/issue_statuses.json').issue_statuses) {
        $statusMap[[int]$s.id] = [bool]$s.is_closed
    }

    $issues = Get-RedmineAllIssues -Config $Config -Headers $Headers -Query @{
        tracker_id = $bugTracker.id
        status_id  = '*'
        created_on = ">=$($startDate.ToString('yyyy-MM-dd'))"
    }

    $inWindow = @($issues | Where-Object {
        ([datetime]$_.created_on) -ge $startDate -and
        ([datetime]$_.created_on) -le $endDate.AddDays(1) -and
        (Test-RedmineTeamMatch (Get-RedmineCustomFieldValue $_ $TeamFieldId) $Team)
    })

    $now = Get-Date
    $groups = @('BugFruit', 'BugDev', 'BugStg')
    $summary = [ordered]@{}
    $staleBugs = @()
    foreach ($g in $groups) {
        $bugsInGroup = @($inWindow | Where-Object { (Get-Dev5BugEnvGroup $_.subject) -eq $g })
        $openBugs = @($bugsInGroup | Where-Object {
            $closed = $statusMap[[int]$_.status.id]
            -not $closed
        })
        $summary[$g] = [PSCustomObject]@{
            LogMoi = $bugsInGroup.Count
            DangTon = $openBugs.Count
            IssueIds = ($bugsInGroup | Select-Object -ExpandProperty id) -join ', '
        }

        # Canh bao: bug dang mo (chua Closed/Rejected/Released - is_closed) VA chua Resolved,
        # da qua $StaleBusinessDays ngay lam viec (khong tinh T7/CN) ke tu created_on.
        foreach ($issue in $openBugs) {
            if ($issue.status.name -ieq 'Resolved') { continue }
            $businessDays = Get-Dev5BusinessDaysElapsed -From ([datetime]$issue.created_on) -To $now
            if ($businessDays -gt $StaleBusinessDays) {
                $staleBugs += [PSCustomObject]@{
                    Group        = $g
                    IssueId      = $issue.id
                    Subject      = $issue.subject
                    Status       = $issue.status.name
                    CreatedOn    = ([datetime]$issue.created_on).ToString('yyyy-MM-dd')
                    BusinessDays = $businessDays
                    Url          = "$($Config.redmine_url.TrimEnd('/'))/issues/$($issue.id)"
                }
            }
        }
    }
    $staleBugs = @($staleBugs | Sort-Object BusinessDays -Descending)

    $unclassified = @($inWindow | Where-Object { -not (Get-Dev5BugEnvGroup $_.subject) })

    return [PSCustomObject]@{
        Available         = $true
        Team              = $Team
        PeriodStart       = $startDate.ToString('yyyy-MM-dd')
        PeriodEnd         = $endDate.ToString('yyyy-MM-dd')
        TotalInWindow     = $inWindow.Count
        UnclassifiedCount = $unclassified.Count
        Groups            = $summary
        StaleBusinessDays = $StaleBusinessDays
        StaleBugs         = $staleBugs
    }
}
