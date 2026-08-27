# Danh gia chat luong/hieu suat 1 ticket qua Redmine: rework ratio (gio activity "Bug Fix"
# / tong gio da log tren toan bo cay subtask) va bug phat sinh tren ticket do, kem nguoi
# log gio fix - de bo sung goc nhin "chat luong" ben canh pipeline BA/Dev/Test hien co cua
# skill nay (chi check file requirements/investigation/testcases co ton tai hay khong).
#
# Khac voi Get-Dev5SprintBugSummary (dev5-flow-bug-summary.ps1): ham do tinh bug moi truong
# test BugFruit/BugDev/BugStg TONG CA TEAM/SPRINT (Redmine khong luu quan he bug<->ticket).
# Ham trong file nay bam THEO 1 TICKET, duyet de quy toan bo cay Task/Bug con (nhieu cap,
# khong chi 1 cap nhu Get-RedmineTimeEntriesForIssueTree cua redmine-kit) de tinh dung effort
# va bug thuc su phat sinh tren chinh ticket do.
#
# Dinh nghia Rework Ratio = tong gio activity "Bug Fix" (ca dev lan test, bat ke log tren
# task/bug nao trong cay) / TONG gio da log tren toan cay (khong loai activity nao) - dung
# mau so la tong that (khop total_spent_hours cua Redmine), KHONG dung tong da bi thieu hoat
# dong nhu cach mot so sheet RCA dang cong (xem ghi chu Lich su trong CLAUDE.md).
#
# Nguong 10% la quy uoc dang dung trong sheet baseline RCA cua team (muc "Rework Ratio > 10%"
# tach rieng ticket can RCA) - tham so hoa qua -ReworkThresholdPercent de doi khi can.

function Get-Dev5DescendantIssues {
    # BFS lay toan bo issue con (nhieu cap) cua 1 ticket goc, giu lai tracker/subject tu
    # chinh response /issues.json (khong can goi rieng tung issue de lay tracker).
    param(
        [Parameter(Mandatory = $true)]$Config,
        [Parameter(Mandatory = $true)]$Headers,
        [Parameter(Mandatory = $true)][int]$RootId
    )
    $root = (Invoke-RedmineGet -Config $Config -Headers $Headers -Path "/issues/$RootId.json").issue
    if (-not $root) { return $null }

    $issueMap = [ordered]@{}
    $issueMap["$RootId"] = [PSCustomObject]@{ Id = $root.id; Subject = $root.subject; Tracker = $root.tracker.name }

    $queue = [System.Collections.Generic.Queue[int]]::new()
    $queue.Enqueue($RootId)
    while ($queue.Count -gt 0) {
        $cur = $queue.Dequeue()
        $resp = Invoke-RedmineGet -Config $Config -Headers $Headers -Path "/issues.json" -Query @{
            parent_id = $cur
            status_id = '*'
            limit = 100
        }
        if ($resp.issues) {
            foreach ($iss in $resp.issues) {
                $key = "$($iss.id)"
                if (-not $issueMap.Contains($key)) {
                    $issueMap[$key] = [PSCustomObject]@{ Id = $iss.id; Subject = $iss.subject; Tracker = $iss.tracker.name }
                    $queue.Enqueue($iss.id)
                }
            }
        }
    }
    return $issueMap
}

function Get-Dev5EpicGroupIds {
    # Ticket khong co quan he parent_id voi nhau (vd 2 ticket tach theo thang cua cung 1
    # yeu cau) nhung dung chung field custom "EpicID" (id 141, gia tri dang "#<ticket_id>")
    # de danh dau cung 1 epic - tim toan bo ticket khac cung EpicID de gop khi user can
    # "gop theo Epic" thay vi chi 1 ticket rieng le. Khac han cay subtask (parent_id) ma
    # Get-Dev5DescendantIssues dang duyet.
    param(
        [Parameter(Mandatory = $true)]$Config,
        [Parameter(Mandatory = $true)]$Headers,
        [Parameter(Mandatory = $true)][int]$TicketId,
        [int]$EpicFieldId = 141
    )
    $root = (Invoke-RedmineGet -Config $Config -Headers $Headers -Path "/issues/$TicketId.json").issue
    if (-not $root) {
        return [PSCustomObject]@{ Available = $false; Reason = "Khong tim thay ticket #$TicketId tren Redmine." }
    }

    $epicField = $root.custom_fields | Where-Object { $_.id -eq $EpicFieldId }
    $epicVal = if ($epicField) { [string]$epicField.value } else { $null }
    if ([string]::IsNullOrWhiteSpace($epicVal)) {
        return [PSCustomObject]@{ Available = $true; EpicValue = $null; TicketIds = @($TicketId) }
    }

    $ids = [System.Collections.Generic.HashSet[int]]::new()
    [void]$ids.Add($TicketId)
    $numericPart = ($epicVal -replace '[^\d]', '')
    if ($numericPart) { [void]$ids.Add([int]$numericPart) }

    # EpicID luu dang "#265139" - thu ca gia tri nguyen goc lan phan so, vi field text tu
    # do co the khong dong nhat format giua cac ticket.
    foreach ($queryVal in @($epicVal, $numericPart) | Select-Object -Unique) {
        if ([string]::IsNullOrWhiteSpace($queryVal)) { continue }
        $resp = Invoke-RedmineGet -Config $Config -Headers $Headers -Path "/issues.json" -Query @{
            "cf_$EpicFieldId" = $queryVal
            status_id  = '*'
            project_id = $root.project.id
            limit      = 100
        }
        if ($resp.issues) {
            foreach ($iss in $resp.issues) { [void]$ids.Add([int]$iss.id) }
        }
    }

    return [PSCustomObject]@{ Available = $true; EpicValue = $epicVal; TicketIds = @($ids | Sort-Object) }
}

function Get-Dev5TicketQuality {
    param(
        [Parameter(Mandatory = $true)]$Config,
        [Parameter(Mandatory = $true)]$Headers,
        [Parameter(Mandatory = $true)][int]$TicketId,
        [string]$ReworkActivity = 'Bug Fix',
        [double]$ReworkThresholdPercent = 10,
        [switch]$GroupByEpic,
        [int]$EpicFieldId = 141
    )

    $rootIds = @($TicketId)
    $epicValue = $null
    if ($GroupByEpic) {
        $epicGroup = Get-Dev5EpicGroupIds -Config $Config -Headers $Headers -TicketId $TicketId -EpicFieldId $EpicFieldId
        if (-not $epicGroup.Available) {
            return [PSCustomObject]@{ Available = $false; Reason = $epicGroup.Reason }
        }
        $rootIds = $epicGroup.TicketIds
        $epicValue = $epicGroup.EpicValue
    }

    $issueMap = [ordered]@{}
    foreach ($rootId in $rootIds) {
        $subMap = Get-Dev5DescendantIssues -Config $Config -Headers $Headers -RootId $rootId
        if (-not $subMap) { continue }
        foreach ($key in $subMap.Keys) {
            if (-not $issueMap.Contains($key)) { $issueMap[$key] = $subMap[$key] }
        }
    }
    if ($issueMap.Count -eq 0) {
        return [PSCustomObject]@{ Available = $false; Reason = "Khong tim thay ticket #$TicketId tren Redmine." }
    }

    $allEntries = @()
    foreach ($key in $issueMap.Keys) {
        $info = $issueMap[$key]
        foreach ($e in (Get-RedmineTimeEntriesForIssue -Config $Config -Headers $Headers -IssueId $info.Id)) {
            $allEntries += [PSCustomObject]@{
                IssueId  = $info.Id
                Tracker  = $info.Tracker
                Subject  = $info.Subject
                UserName = $e.user.name
                Hours    = [decimal]$e.hours
                SpentOn  = $e.spent_on
                Activity = $e.activity.name
            }
        }
    }

    $totalHours = ($allEntries | Measure-Object -Property Hours -Sum).Sum
    if (-not $totalHours) { $totalHours = 0 }

    $reworkEntries = @($allEntries | Where-Object { $_.Activity -eq $ReworkActivity })
    $reworkHours = ($reworkEntries | Measure-Object -Property Hours -Sum).Sum
    if (-not $reworkHours) { $reworkHours = 0 }
    $reworkRatio = if ($totalHours -gt 0) { [math]::Round(([double]$reworkHours / [double]$totalHours) * 100, 2) } else { 0 }

    $byActivity = $allEntries | Group-Object Activity | ForEach-Object {
        [PSCustomObject]@{ Activity = $_.Name; Hours = ($_.Group | Measure-Object -Property Hours -Sum).Sum }
    } | Sort-Object Hours -Descending

    $bugs = @()
    foreach ($key in $issueMap.Keys) {
        $info = $issueMap[$key]
        if ($info.Tracker -ne 'Bug') { continue }
        $bEntries = @($allEntries | Where-Object { $_.IssueId -eq $info.Id })
        $bHours = ($bEntries | Measure-Object -Property Hours -Sum).Sum
        if (-not $bHours) { $bHours = 0 }
        $byUser = $bEntries | Group-Object UserName | ForEach-Object {
            [PSCustomObject]@{ User = $_.Name; Hours = ($_.Group | Measure-Object -Property Hours -Sum).Sum }
        } | Sort-Object Hours -Descending
        $bugs += [PSCustomObject]@{
            IssueId = $info.Id
            Subject = $info.Subject
            Hours   = $bHours
            ByUser  = $byUser
            Url     = "$($Config.redmine_url.TrimEnd('/'))/issues/$($info.Id)"
        }
    }
    $bugs = @($bugs | Sort-Object Hours -Descending)

    $reworkByUser = $reworkEntries | Group-Object UserName | ForEach-Object {
        [PSCustomObject]@{ User = $_.Name; Hours = ($_.Group | Measure-Object -Property Hours -Sum).Sum }
    } | Sort-Object Hours -Descending

    return [PSCustomObject]@{
        Available              = $true
        TicketId               = $TicketId
        GroupedByEpic          = [bool]$GroupByEpic
        EpicValue              = $epicValue
        GroupTicketIds         = $rootIds
        TotalHours             = $totalHours
        ReworkActivity         = $ReworkActivity
        ReworkHours            = $reworkHours
        ReworkRatioPercent     = $reworkRatio
        ReworkThresholdPercent = $ReworkThresholdPercent
        OverThreshold          = ($reworkRatio -gt $ReworkThresholdPercent)
        ByActivity             = $byActivity
        BugCount               = $bugs.Count
        Bugs                   = $bugs
        ReworkByUser           = $reworkByUser
        DescendantCount        = $issueMap.Count - $rootIds.Count
    }
}
