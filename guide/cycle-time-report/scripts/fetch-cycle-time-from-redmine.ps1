# Script TU DONG lay du lieu Redmine that + tinh cycle time — thay the cho quy trinh tra tay qua
# chat da lam cho version 260821. Dung REST API Redmine truc tiep (KHONG qua MCP — script nay
# chay doc lap, khong co truy cap MCP tool cua Claude).
#
# Quy trinh (dung logic da chot voi user 2026-08-27/28):
#   1. Tim ticket goc: fixed_version=<FixedVersionId> + Prod Release=Yes (cf 131) + Team (cf 86).
#   2. Voi ticket goc co tag "[N]月一部実装": tim ticket con qua quan he `relates`, giu ticket co
#      tag "[N]月事前開発" VA cung Team.
#   3. Voi CA root lan sub: xac dinh nhanh CodingPhase/Test (loai nhanh BA・ITCom) -> gom time
#      entry cua nguoi Dev/Test (ten khop -RoleNamePattern) -> MIN(spent_on) = ngay bat dau.
#   4. Voi CA root lan sub: lay TOAN BO cay con/chau (khong gioi han nhanh) -> gom time entry ->
#      MAX(spent_on) = ngay ket thuc (KHONG dung ngay Released).
#   5. Tinh cycle time (business/calendar days), in bang + ghi .md, tuy chon -Push len GitHub.
#
# Vi du:
#   & .\scripts\fetch-cycle-time-from-redmine.ps1 -FixedVersionId 271 -VersionLabel 260821 -Push

param(
    [Parameter(Mandatory)][int]$FixedVersionId,
    [Parameter(Mandatory)][string]$VersionLabel,
    [string]$Team,
    [ValidateSet('BusinessDays', 'CalendarDays')][string]$Unit = 'BusinessDays',
    [string]$RoleNamePattern,
    [string]$StartBranchPattern,
    [string[]]$HolidayDates = @(),
    [switch]$Push,
    [string]$GithubOwner,
    [string]$GithubRepo,
    [string]$OutMarkdown
)

$skillRoot = Split-Path $PSScriptRoot -Parent
. "$PSScriptRoot\lib\redmine-client.ps1"
. "$PSScriptRoot\lib\cycle-time-calc.ps1"
. "$PSScriptRoot\lib\cycle-time-groups.ps1"

$cfg = Import-CycleTimeConfig -SkillRoot $skillRoot
$redmineUrl = Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_REDMINE_URL' 'https://redmine.famishare.jp'
$apiKeyFile = Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_API_KEY_FILE' 'api-key.local.md'
$prodReleaseFieldId = [int](Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_PROD_RELEASE_FIELD_ID' '131')
$teamFieldId = [int](Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_TEAM_FIELD_ID' '86')
$ticketTypeFieldId = [int](Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_TICKET_TYPE_FIELD_ID' '140')
if (-not $Team) { $Team = Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_TEAM' 'DEV05' }
if (-not $RoleNamePattern) { $RoleNamePattern = Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_ROLE_NAME_PATTERN' 'Te|ty|ja' }
if (-not $StartBranchPattern) { $StartBranchPattern = Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_START_BRANCH_PATTERN' '^\s*\[(CodingPhase|Test)\]' }
if (-not $GithubOwner) { $GithubOwner = Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_GITHUB_OWNER' 'dr-joy' }
if (-not $GithubRepo) { $GithubRepo = Get-CycleTimeConfigValue $cfg 'CYCLE_TIME_GITHUB_REPO' 'dev5-flow-process' }
if (-not $OutMarkdown) { $OutMarkdown = Join-Path $skillRoot "data\reports\$VersionLabel-cycle-time.md" }

$apiKey = Get-RedmineApiKey -SkillRoot $skillRoot -ApiKeyFile $apiKeyFile
$headers = Get-RedmineHeaders -ApiKey $apiKey

# --- Buoc 1: Ticket goc (fixed_version + Prod Release=Yes), loc Team client-side (cf value co
# hau to ten leader thay doi, vd "DEV05：タム", khong loc chinh xac qua API duoc) ------------------
Write-Host "=== Buoc 1: Tim ticket goc (fixed_version=$FixedVersionId, ProdRelease=Yes, Team=$Team) ===" -ForegroundColor Cyan
$rootIssuesRaw = Get-RedmineAllIssues -RedmineUrl $redmineUrl -Headers $headers -Query @{
    status_id = '*'; fixed_version_id = $FixedVersionId; "cf_$prodReleaseFieldId" = '1'
}
$rootIssuesRaw = @($rootIssuesRaw | Where-Object { Test-RedmineTeamMatch (Get-RedmineCustomFieldValue $_ $teamFieldId) $Team })
Write-Host ("Tim thay {0} ticket goc:" -f $rootIssuesRaw.Count)
foreach ($r in $rootIssuesRaw) { Write-Host ("  #{0} {1}" -f $r.id, $r.subject) }
if ($rootIssuesRaw.Count -eq 0) {
    Write-Warning "Khong tim thay ticket nao khop dieu kien. Dung lai, kiem tra FixedVersionId/Team."
    exit 0
}

# --- Buoc 2: Xac dinh ticket bi tach theo thang (neu co), qua quan he 'relates' -------------------
Write-Host "`n=== Buoc 2: Xac dinh ticket tach thang ===" -ForegroundColor Cyan
$rootTickets = @()
foreach ($root in $rootIssuesRaw) {
    $rootObj = [pscustomobject]@{
        id = [int]$root.id; subject = [string]$root.subject
        sprint = $VersionLabel; assigned_to = if ($root.assigned_to) { $root.assigned_to.name } else { '' }
        tracker = (Get-RedmineCustomFieldValue $root $ticketTypeFieldId)
        related = @()
    }
    $rootMatch = Test-PartialReleaseTitle -Subject $rootObj.subject
    if ($rootMatch.is_match) {
        $relations = Get-RedmineIssueRelations -RedmineUrl $redmineUrl -Headers $headers -IssueId $rootObj.id
        $relatesOnly = @($relations | Where-Object { $_.relation_type -eq 'relates' })
        $subs = @()
        foreach ($rel in $relatesOnly) {
            $otherId = Get-RedmineRelatedIssueId -Relation $rel -FromIssueId $rootObj.id
            $otherResp = Invoke-RedmineGet -RedmineUrl $redmineUrl -Headers $headers -Path "/issues/$otherId.json"
            $otherIssue = $otherResp.issue
            $otherMatch = Test-PartialReleaseTitle -Subject $otherIssue.subject
            $otherTeamOk = Test-RedmineTeamMatch (Get-RedmineCustomFieldValue $otherIssue $teamFieldId) $Team
            if ($otherMatch.is_match -and $otherTeamOk) {
                $subs += [pscustomobject]@{
                    id = [int]$otherIssue.id; subject = [string]$otherIssue.subject
                    sprint = $VersionLabel; assigned_to = if ($otherIssue.assigned_to) { $otherIssue.assigned_to.name } else { '' }
                    tracker = (Get-RedmineCustomFieldValue $otherIssue $ticketTypeFieldId)
                }
            }
        }
        $rootObj.related = $subs
        if ($subs.Count -gt 0) {
            Write-Host ("  #{0} bi tach -> {1} ticket con: {2}" -f $rootObj.id, $subs.Count, (($subs | ForEach-Object { "#$($_.id)" }) -join ', '))
        } else {
            Write-Host ("  #{0} co tag tach thang nhung khong tim thay ticket con hop le" -f $rootObj.id)
        }
    }
    $rootTickets += $rootObj
}

# --- Buoc 3+4: Voi tung group, lay time entry cho moc bat dau (nhanh CodingPhase/Test, nguoi
# Dev/Test) va moc ket thuc (toan bo cay con/chau, khong gioi han nhanh) --------------------------
Write-Host "`n=== Buoc 3-4: Lay time entries (co the mat vai phut tuy so ticket con/chau) ===" -ForegroundColor Cyan
$startEntriesByRootId = @{}
$endEntriesByRootId = @{}

foreach ($rootObj in $rootTickets) {
    $group = Resolve-CycleTimeContentGroup -RootTicket $rootObj
    $ticketsInGroup = @($group.root) + @($group.sub_tickets)
    Write-Host ("  Group #{0} ({1} ticket trong group)..." -f $rootObj.id, $ticketsInGroup.Count)

    # END: toan bo cay con/chau, khong gioi han nhanh
    $endIds = [System.Collections.Generic.List[int]]::new()
    $spentHoursMap = @{}
    foreach ($t in $ticketsInGroup) {
        [void]$endIds.Add([int]$t.id)
        $desc = Get-RedmineDescendantIssues -RedmineUrl $redmineUrl -Headers $headers -ParentId $t.id
        foreach ($d in $desc) {
            [void]$endIds.Add([int]$d.id)
            if ($null -ne $d.spent_hours) { $spentHoursMap[[string]$d.id] = $d.spent_hours }
        }
    }
    $endIdsUnique = @($endIds | Select-Object -Unique)
    $endEntries = Get-RedmineTimeEntriesForIssues -RedmineUrl $redmineUrl -Headers $headers -IssueIds $endIdsUnique -SpentHoursById $spentHoursMap
    $endEntriesByRootId[[string]$rootObj.id] = $endEntries

    # START: chi nhanh CodingPhase/Test (loai BA・ITCom), chi nguoi Dev/Test (RoleNamePattern)
    $startIds = [System.Collections.Generic.List[int]]::new()
    foreach ($t in $ticketsInGroup) {
        $directChildren = Get-RedmineDirectChildren -RedmineUrl $redmineUrl -Headers $headers -ParentId $t.id
        $branchRoots = @($directChildren | Where-Object { $_.subject -match $StartBranchPattern })
        foreach ($b in $branchRoots) {
            [void]$startIds.Add([int]$b.id)
            $bDesc = Get-RedmineDescendantIssues -RedmineUrl $redmineUrl -Headers $headers -ParentId $b.id
            foreach ($d in $bDesc) { [void]$startIds.Add([int]$d.id) }
        }
    }
    $startIdsUnique = @($startIds | Select-Object -Unique)
    $startEntriesRaw = Get-RedmineTimeEntriesForIssues -RedmineUrl $redmineUrl -Headers $headers -IssueIds $startIdsUnique -SpentHoursById $spentHoursMap
    $startEntries = @($startEntriesRaw | Where-Object { $_.user.name -match $RoleNamePattern })
    $startEntriesByRootId[[string]$rootObj.id] = $startEntries

    Write-Host ("    end: {0} ticket con/chau, {1} time entry | start: {2} ticket nhanh Coding/Test, {3} time entry (nguoi Dev/Test)" -f `
        $endIdsUnique.Count, $endEntries.Count, $startIdsUnique.Count, $startEntries.Count)
}

# --- Buoc 5: Tinh cycle time -----------------------------------------------------------------
Write-Host "`n=== Buoc 5: Tinh cycle time ===" -ForegroundColor Cyan
$analysis = Invoke-CycleTimeGroupAnalysis -RootTickets $rootTickets -Unit $Unit `
    -StartMode CodingTestLog -StartTimeEntriesByRootId $startEntriesByRootId `
    -EndMode LastTimeLog -TimeEntriesByRootId $endEntriesByRootId

$analysis.groups | Sort-Object cycle_time -Descending | Format-Table id, is_split, sub_ticket_count, started_at, ended_at, cycle_time, skip_reason -AutoSize
Write-Host "=== Tong quan ===" -ForegroundColor Cyan
$analysis.overall | Format-List
if ($analysis.skipped.no_start_time_entries -gt 0 -or $analysis.skipped.no_time_entries -gt 0) {
    Write-Warning ("Bo qua: {0} group khong co time entry o nhanh Coding/Test, {1} group khong co time entry nao ca" -f `
        $analysis.skipped.no_start_time_entries, $analysis.skipped.no_time_entries)
}

# --- Ghi bao cao .md --------------------------------------------------------------------------
New-Item -ItemType Directory -Force -Path (Split-Path $OutMarkdown) | Out-Null
$unitLabel = if ($Unit -eq 'BusinessDays') { 'ngay lam viec' } else { 'ngay lich' }
$md = @()
$md += "# Cycle Time — $VersionLabel ($Team, Prod Release = Yes)"
$md += ""
$md += "Nguon: Redmine REST API (script tu dong `fetch-cycle-time-from-redmine.ps1`). Bat dau = log"
$md += "time dau tien tren nhanh CodingPhase/Test boi nguoi ten khop `` $RoleNamePattern ``. Ket thuc ="
$md += "log time cuoi cung trong toan bo cay con/chau (khong tinh ngay Released)."
$md += ""
$md += "## Tong quan ($($analysis.overall.count) ticket/group), don vi $unitLabel"
$md += ""
$md += "| count | mean | median | p85 | min | max |"
$md += "| --- | --- | --- | --- | --- | --- |"
$o = $analysis.overall
$md += "| $($o.count) | $($o.mean) | $($o.median) | $($o.p85) | $($o.min) | $($o.max) |"
$md += ""
$md += "## Chi tiet"
$md += "| Ticket goc | Bi tach? | Bat dau | Ket thuc | Cycle time ($unitLabel) | Ghi chu |"
$md += "| --- | --- | --- | --- | --- | --- |"
foreach ($g in ($analysis.groups | Sort-Object cycle_time -Descending)) {
    $splitLabel = if ($g.is_split) { "Co ($($g.sub_ticket_count) con)" } else { "Khong" }
    $note = if ($g.skip_reason) { $g.skip_reason } else { "" }
    $startStr = if ($g.started_at) { ([datetime]$g.started_at).ToString('yyyy-MM-dd') } else { "-" }
    $endStr = if ($g.ended_at) { ([datetime]$g.ended_at).ToString('yyyy-MM-dd') } else { "-" }
    $cycleStr = if ($null -ne $g.cycle_time) { $g.cycle_time } else { "-" }
    $md += "| [#$($g.id)](https://redmine.famishare.jp/issues/$($g.id)) | $splitLabel | $startStr | $endStr | **$cycleStr** | $note |"
}
$md -join "`n" | Set-Content -Path $OutMarkdown -Encoding UTF8
Write-Host "`nDa ghi bao cao: $OutMarkdown" -ForegroundColor Green

if ($Push) {
    Write-Host "`n=== Push len GitHub ===" -ForegroundColor Cyan
    & "$PSScriptRoot\push-report-to-github.ps1" -Version $VersionLabel -LocalMarkdown $OutMarkdown -Owner $GithubOwner -Repo $GithubRepo
}
