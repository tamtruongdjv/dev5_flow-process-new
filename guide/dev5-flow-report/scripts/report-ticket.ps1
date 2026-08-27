# Bao cao trang thai pipeline BA->Dev->Test cho 1 TICKET DON LE - tu tim folder
# o bat ky sprint nao trong repo (khong can biet truoc sprint), doi chieu Redmine.

param(
    [Parameter(Mandatory = $true)][int]$TicketId,
    [string]$Owner = 'dr-joy',
    [string]$Repo = 'dev5-flow-process',
    [switch]$NoRedmine,
    [switch]$CheckQuality,
    [switch]$GroupByEpic,
    [double]$ReworkThresholdPercent = 10,
    [string]$OutFile
)

. "$PSScriptRoot\lib\dev5-flow-git-report.ps1"

$ticketPath = Find-Dev5TicketFolder -Owner $Owner -Repo $Repo -TicketId $TicketId
if (-not $ticketPath) {
    Write-Warning "Khong tim thay folder cho ticket #$TicketId trong repo $Owner/$Repo - ticket chua duoc scaffold (chay dev5-flow-scaffold truoc), hoac sai id."
    return
}

$sprint = ($ticketPath -split '/')[0]
$stage = Get-Dev5TicketStage -Owner $Owner -Repo $Repo -TicketPath $ticketPath

$subject = ''
$redmineStatus = ''
$assignedTo = ''
$dueDate = ''
$tracker = ''

if (-not $NoRedmine) {
    . "C:/Users/tam.truong/Desktop/drjoy/redmine-kit/scripts/lib/redmine-client.ps1"
    $cfg = Get-RedmineKitConfig
    $headers = Get-RedmineHeaders -Config $cfg
    try {
        $issue = (Invoke-RedmineGet -Config $cfg -Headers $headers -Path "/issues/$TicketId.json").issue
        if ($issue) {
            $subject       = $issue.subject
            $redmineStatus = $issue.status.name
            $tracker       = $issue.tracker.name
            $assignedTo    = $(if ($issue.assigned_to) { $issue.assigned_to.name } else { '(chua gan)' })
            $dueDate       = $(if ($issue.due_date) { $issue.due_date } else { '' })
        }
    } catch {
        $subject = '(khong tra duoc tren Redmine)'
    }
}

$quality = $null
if ($CheckQuality) {
    if ($NoRedmine) {
        Write-Warning "-CheckQuality can Redmine API, bo qua vi da truyen -NoRedmine."
    } else {
        . "C:/Users/tam.truong/Desktop/drjoy/redmine-kit/scripts/lib/get-time-entries.ps1"
        . "$PSScriptRoot\lib\dev5-flow-quality.ps1"
        $epicNote = if ($GroupByEpic) { " (gop theo EpicID neu co)" } else { "" }
        Write-Host "Dang tinh rework ratio / bug tren toan bo cay subtask cua #$TicketId$epicNote (co the mat vai chuc giay)..."
        $quality = Get-Dev5TicketQuality -Config $cfg -Headers $headers -TicketId $TicketId -ReworkThresholdPercent $ReworkThresholdPercent -GroupByEpic:$GroupByEpic
    }
}

Write-Host "Ticket #$TicketId - sprint '$sprint' - folder: $ticketPath"
if ($subject) { Write-Host "Subject: $subject | Tracker: $tracker | Status: $redmineStatus | Assigned: $assignedTo | Due: $dueDate" }
Write-Host ""
Write-Host "BA (requirements.md):   $($stage.BA)"
Write-Host "Dev (investigation.md): $($stage.Dev)"
Write-Host "Test (testcases.md):    $($stage.Test)"
Write-Host "Trang thai tong:        $($stage.Overall)"

if ($quality) {
    Write-Host ""
    if ($quality.Available) {
        $ratioColor = if ($quality.OverThreshold) { 'Yellow' } else { 'White' }
        if ($quality.GroupedByEpic -and $quality.GroupTicketIds.Count -gt 1) {
            $groupStr = ($quality.GroupTicketIds | ForEach-Object { "#$_" }) -join ', '
            Write-Host "Gop theo EpicID '$($quality.EpicValue)': $groupStr"
        } elseif ($GroupByEpic) {
            Write-Host "Gop theo EpicID: ticket khong co EpicID hoac khong tim thay ticket khac cung Epic - chi tinh rieng #$TicketId."
        }
        Write-Host "Chat luong / Rework (toan bo $($quality.DescendantCount) subtask con):"
        Write-Host "  Tong gio da log: $($quality.TotalHours)h | Rework ('$($quality.ReworkActivity)'): $($quality.ReworkHours)h" -ForegroundColor $ratioColor
        Write-Host "  Rework Ratio: $($quality.ReworkRatioPercent)% (nguong $($quality.ReworkThresholdPercent)%) -> $(if ($quality.OverThreshold) { 'VUOT NGUONG' } else { 'OK' })" -ForegroundColor $ratioColor
        if ($quality.BugCount -gt 0) {
            Write-Host "  So bug phat sinh: $($quality.BugCount)"
            foreach ($b in $quality.Bugs) {
                $byUserStr = ($b.ByUser | ForEach-Object { "$($_.User) $($_.Hours)h" }) -join ', '
                Write-Host "    - #$($b.IssueId) ($($b.Hours)h, $byUserStr): $($b.Subject)"
            }
        }
    } else {
        Write-Warning "Bo qua quality check: $($quality.Reason)"
    }
}

if (-not $OutFile) {
    $reportDir = Join-Path $PSScriptRoot "..\data\reports"
    New-Item -ItemType Directory -Force -Path $reportDir | Out-Null
    $OutFile = Join-Path $reportDir "ticket-$TicketId.md"
}

$md = New-Object System.Text.StringBuilder
[void]$md.AppendLine("# Bao cao pipeline BA->Dev->Test - Ticket #$TicketId")
[void]$md.AppendLine("")
[void]$md.AppendLine("Sprint: $sprint | Folder: ``$ticketPath``")
if ($subject) {
    [void]$md.AppendLine("")
    [void]$md.AppendLine("Subject: $subject")
    [void]$md.AppendLine("Tracker: $tracker | Redmine Status: $redmineStatus | Assigned To: $assignedTo | Due Date: $dueDate")
}
[void]$md.AppendLine("")
[void]$md.AppendLine("| Stage | File | Trang thai |")
[void]$md.AppendLine("| --- | --- | --- |")
[void]$md.AppendLine("| BA | requirements.md | $($stage.BA) |")
[void]$md.AppendLine("| Dev | investigation.md | $($stage.Dev) |")
[void]$md.AppendLine("| Test | testcases.md | $($stage.Test) |")
[void]$md.AppendLine("")
[void]$md.AppendLine("Trang thai tong: **$($stage.Overall)**")

if ($quality) {
    [void]$md.AppendLine("")
    [void]$md.AppendLine("## Chat luong / Hieu suat (Rework)")
    [void]$md.AppendLine("")
    if ($quality.Available) {
        if ($quality.GroupedByEpic -and $quality.GroupTicketIds.Count -gt 1) {
            $groupStr = ($quality.GroupTicketIds | ForEach-Object { "#$_" }) -join ', '
            [void]$md.AppendLine("Gop theo EpicID ``$($quality.EpicValue)``: $groupStr (moi ticket duyet de quy toan bo subtask rieng).")
        } else {
            [void]$md.AppendLine("Tinh tren toan bo $($quality.DescendantCount) subtask con (de quy), khong chi 1 cap.")
        }
        [void]$md.AppendLine("")
        [void]$md.AppendLine("| Chi so | Gia tri |")
        [void]$md.AppendLine("| --- | --- |")
        [void]$md.AppendLine("| Tong gio da log | $($quality.TotalHours)h |")
        [void]$md.AppendLine("| Rework hours (activity '$($quality.ReworkActivity)') | $($quality.ReworkHours)h |")
        [void]$md.AppendLine("| Rework Ratio | **$($quality.ReworkRatioPercent)%** (nguong $($quality.ReworkThresholdPercent)%) |")
        [void]$md.AppendLine("| Ket luan | $(if ($quality.OverThreshold) { '**VUOT NGUONG** - can xem lai nguyen nhan' } else { 'OK' }) |")
        [void]$md.AppendLine("| So bug phat sinh (tracker Bug trong cay) | $($quality.BugCount) |")

        if ($quality.BugCount -gt 0) {
            [void]$md.AppendLine("")
            [void]$md.AppendLine("### Bug phat sinh")
            [void]$md.AppendLine("")
            [void]$md.AppendLine("| Bug | Gio fix | Nguoi log | Subject |")
            [void]$md.AppendLine("| --- | --- | --- | --- |")
            foreach ($b in $quality.Bugs) {
                $bSubject = $b.Subject -replace '\|', '\|'
                $byUserStr = ($b.ByUser | ForEach-Object { "$($_.User) $($_.Hours)h" }) -join ', '
                [void]$md.AppendLine("| [#$($b.IssueId)]($($b.Url)) | $($b.Hours)h | $byUserStr | $bSubject |")
            }
        }

        if ($quality.ReworkByUser.Count -gt 0) {
            [void]$md.AppendLine("")
            [void]$md.AppendLine("### Rework theo nguoi log (activity '$($quality.ReworkActivity)', ca dev lan test)")
            [void]$md.AppendLine("")
            [void]$md.AppendLine("| Nguoi | Gio |")
            [void]$md.AppendLine("| --- | --- |")
            foreach ($u in $quality.ReworkByUser) {
                [void]$md.AppendLine("| $($u.User) | $($u.Hours)h |")
            }
        }
    } else {
        [void]$md.AppendLine("_Khong lay duoc: $($quality.Reason)_")
    }
}

Set-Content -Path $OutFile -Value $md.ToString() -Encoding utf8
Write-Host ""
Write-Host "Da ghi bao cao: $OutFile"
