# Dam bao co folder cho 1 ticket trong repo dev5-flow-process.
# 1) Tim folder ticket o bat ky sprint nao (repo tree) - folder ten = dung ticket id.
# 2) Khong thay -> goi Redmine lay fixed_version cua ticket -> confirm -> tu tao folder.
# Dung cho skill downstream (BA/Dev/Test) truoc khi ghi output - khong doan sprint neu ticket chua gan version.

param(
    [Parameter(Mandatory = $true)][int]$TicketId,
    [string]$Owner = 'dr-joy',
    [string]$Repo = 'dev5-flow-process',
    [switch]$AutoCreate
)

. "C:/Users/tam.truong/Desktop/drjoy/redmine-kit/scripts/lib/redmine-client.ps1"
. "$PSScriptRoot\lib\dev5-flow-git.ps1"

function Resolve-VersionNameById {
    param([hashtable]$Config, [int]$VersionId)
    $path = Join-Path $Config.kit_root 'data\sprint_versions.md'
    foreach ($line in Get-Content $path -Encoding UTF8) {
        if ($line -match '^\|\s*(\d+)\s*\|\s*(\S+)\s*\|') {
            if ([int]$Matches[1] -eq $VersionId) { return $Matches[2] }
        }
    }
    return $null
}

$existing = Find-Dev5TicketFolder -Owner $Owner -Repo $Repo -TicketId $TicketId
if ($existing) {
    Write-Host "Da co folder: $existing"
    return
}

Write-Host "Chua co folder cho ticket #$TicketId trong repo $Owner/$Repo - tra Redmine de xac dinh sprint..."

$cfg = Get-RedmineKitConfig
$headers = Get-RedmineHeaders -Config $cfg
$issue = (Invoke-RedmineGet -Config $cfg -Headers $headers -Path "/issues/$TicketId.json").issue

if (-not $issue.fixed_version) {
    Write-Host "Ticket #$TicketId chua gan sprint/fixed_version tren Redmine - khong the tu xac dinh folder, can confirm thu cong."
    return
}

$versionId = $issue.fixed_version.id
$versionName = Resolve-VersionNameById -Config $cfg -VersionId $versionId
if (-not $versionName) {
    Write-Host "Ticket #$TicketId thuoc version id $versionId nhung khong tim thay name trong sprint_versions.md (co the snapshot cu) - can confirm thu cong."
    return
}

$relPath = "$versionName/$TicketId/.gitkeep"
Write-Host "Xac nhan: ticket #$TicketId ('$($issue.subject)') thuoc sprint '$versionName' -> folder du kien: $relPath"

if (-not $AutoCreate) {
    Write-Host "(chay lai voi -AutoCreate de tao folder nay)"
    return
}

Write-Dev5GhFile -Owner $Owner -Repo $Repo -Path $relPath `
    -Message "scaffold: ticket #$TicketId ($versionName)" `
    -Content "Ticket #$TicketId - scaffold folder, sprint $versionName.`n"
Write-Host "Da tao: $relPath"
