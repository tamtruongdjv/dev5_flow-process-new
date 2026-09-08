# Tao folder ticket cho 1 sprint trong repo dev5-flow-process (GitHub API qua gh CLI).
# Input: version id hoac version name (vd 271 hoac 260821) - resolve THANG TU REDMINE
# (khong doc file cache sprint_versions.md nua - luon thay version moi nhat tren Redmine).
# Output: 1 folder/ticket dang "<version_name>/<ticket_id>/.gitkeep" (bo qua tracker Bug).

param(
    [Parameter(Mandatory = $true)][string]$VersionIdOrName,
    [string]$Project = 'drjoy_vn',
    [string]$Team = 'DEV05',
    [int]$TeamFieldId = 86,
    [int]$ProdReleaseFieldId = 131,
    [string]$Owner = 'dr-joy',
    [string]$Repo = 'dev5-flow-process',
    [switch]$DryRun
)

. "C:/Users/tam.truong/Desktop/drjoy/redmine-kit/scripts/lib/redmine-client.ps1"
. "$PSScriptRoot\lib\dev5-flow-git.ps1"

function Resolve-Version {
    param([string]$VersionInput, [hashtable]$Config, [hashtable]$Headers, [string]$Project)
    if ($VersionInput -match '^\d+$') {
        $v = (Invoke-RedmineGet -Config $Config -Headers $Headers -Path "/versions/$VersionInput.json").version
        if ($v) { return [PSCustomObject]@{ Id = [int]$v.id; Name = $v.name } }
    }
    $all = (Invoke-RedmineGet -Config $Config -Headers $Headers -Path "/projects/$Project/versions.json").versions
    $match = $all | Where-Object { "$($_.id)" -eq $VersionInput -or $_.name -eq $VersionInput } | Select-Object -First 1
    if ($match) { return [PSCustomObject]@{ Id = [int]$match.id; Name = $match.name } }
    throw "Khong tim thay version '$VersionInput' tren Redmine (project $Project) - kiem tra lai id/name."
}

$cfg = Get-RedmineKitConfig
$headers = Get-RedmineHeaders -Config $cfg
$version = Resolve-Version -VersionInput $VersionIdOrName -Config $cfg -Headers $headers -Project $Project

Write-Host "Sprint: $($version.Name) (version id $($version.Id)) -> repo $Owner/$Repo -> team loc: $Team (custom field $TeamFieldId)"

# Redmine khong ho tro loc team qua query param tin cay duoc (cf_<id>=... tra ve 0 sai),
# nen phai fetch toan bo issue theo fixed_version_id (co the vai nghin ticket toan du an)
# roi loc team phia client bang Test-RedmineTeamMatch. In progress theo trang de biet con song.
$issues = @()
$offset = 0
$limit = 100
$total = $null
do {
    $resp = Invoke-RedmineGet -Config $cfg -Headers $headers -Path "/issues.json" -Query @{
        fixed_version_id = $version.Id
        status_id        = '*'
        limit             = $limit
        offset            = $offset
    }
    if ($resp.issues) { $issues += $resp.issues }
    $total = [int]$resp.total_count
    $offset += $limit
    Write-Host "  fetch $offset/$total..."
} while ($issues.Count -lt $total)

$results = @()
foreach ($issue in $issues) {
    $trackerName = $issue.tracker.name

    if ($issue.parent) {
        continue
    }

    if (-not (Test-RedmineTeamMatch (Get-RedmineCustomFieldValue $issue $TeamFieldId) $Team)) {
        $results += [PSCustomObject]@{ Ticket = $issue.id; Subject = $issue.subject; Tracker = $trackerName; Action = "skip (khong phai team $Team)" }
        continue
    }

    $prodRelease = [string](Get-RedmineCustomFieldValue $issue $ProdReleaseFieldId)
    if ($prodRelease -ne '1') {
        $results += [PSCustomObject]@{ Ticket = $issue.id; Subject = $issue.subject; Tracker = $trackerName; Action = "skip (Prod Release != yes)" }
        continue
    }

    if ($trackerName -match 'Bug') {
        $results += [PSCustomObject]@{ Ticket = $issue.id; Subject = $issue.subject; Tracker = $trackerName; Action = 'skip (Bug tracker - khong dung schema nay)' }
        continue
    }

    $relPath = "$($version.Name)/$($issue.id)/.gitkeep"
    $existingSha = Get-Dev5GhFileSha -Owner $Owner -Repo $Repo -Path $relPath

    if ($existingSha) {
        $results += [PSCustomObject]@{ Ticket = $issue.id; Subject = $issue.subject; Tracker = $trackerName; Action = 'exists' }
        continue
    }

    if ($DryRun) {
        $results += [PSCustomObject]@{ Ticket = $issue.id; Subject = $issue.subject; Tracker = $trackerName; Action = 'would create (dry-run)' }
        continue
    }

    Write-Dev5GhFile -Owner $Owner -Repo $Repo -Path $relPath `
        -Message "scaffold: ticket #$($issue.id) ($($version.Name))" `
        -Content "Ticket #$($issue.id) - scaffold folder, sprint $($version.Name).`n"
    $results += [PSCustomObject]@{ Ticket = $issue.id; Subject = $issue.subject; Tracker = $trackerName; Action = 'created' }
}

$results | Format-Table -AutoSize
$created = ($results | Where-Object Action -eq 'created').Count
$exists = ($results | Where-Object Action -eq 'exists').Count
$skipped = ($results | Where-Object { $_.Action -like 'skip*' }).Count
Write-Host ""
Write-Host "Tong: $($results.Count) ticket. Created: $created, Exists: $exists, Skip Bug: $skipped"
