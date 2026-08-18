# Bao cao trang thai pipeline BA->Dev->Test cho 1 TICKET DON LE - tu tim folder
# o bat ky sprint nao trong repo (khong can biet truoc sprint), doi chieu Redmine.

param(
    [Parameter(Mandatory = $true)][int]$TicketId,
    [string]$Owner = 'dr-joy',
    [string]$Repo = 'dev5-flow-process',
    [switch]$NoRedmine,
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

Write-Host "Ticket #$TicketId - sprint '$sprint' - folder: $ticketPath"
if ($subject) { Write-Host "Subject: $subject | Tracker: $tracker | Status: $redmineStatus | Assigned: $assignedTo | Due: $dueDate" }
Write-Host ""
Write-Host "BA (requirements.md):   $($stage.BA)"
Write-Host "Dev (investigation.md): $($stage.Dev)"
Write-Host "Test (testcases.md):    $($stage.Test)"
Write-Host "Trang thai tong:        $($stage.Overall)"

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

Set-Content -Path $OutFile -Value $md.ToString() -Encoding utf8
Write-Host ""
Write-Host "Da ghi bao cao: $OutFile"
