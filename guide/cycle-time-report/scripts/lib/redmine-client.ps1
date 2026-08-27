# Shared Redmine REST API client — vendored, tu chua (khong phu thuoc kit ngoai skill), cung
# pattern voi estimate-report/scripts/lib/redmine-client.ps1. Dung REST API truc tiep (KHONG qua
# MCP) vi script nay chay doc lap, khong co truy cap MCP tool cua Claude.

function Import-CycleTimeConfig {
    # Doc config.env (KEY=VALUE, bo qua comment/dong trong). Tra ve hashtable (co the rong).
    param([string]$SkillRoot, [string]$ConfigFile = "config.env")
    $map = @{}
    $path = Join-Path $SkillRoot $ConfigFile
    if (-not (Test-Path $path)) { return $map }
    foreach ($line in Get-Content $path -Encoding UTF8) {
        $t = $line.Trim()
        if ($t -eq '' -or $t.StartsWith('#')) { continue }
        $eq = $t.IndexOf('=')
        if ($eq -lt 1) { continue }
        $key = $t.Substring(0, $eq).Trim()
        $val = $t.Substring($eq + 1).Trim()
        if (($val.StartsWith('"') -and $val.EndsWith('"')) -or ($val.StartsWith("'") -and $val.EndsWith("'"))) {
            $val = $val.Substring(1, $val.Length - 2)
        }
        $map[$key] = $val
    }
    return $map
}

function Get-CycleTimeConfigValue {
    param([hashtable]$Config, [string]$Key, [string]$Default = "")
    if ($null -ne $Config -and $Config.ContainsKey($Key) -and -not [string]::IsNullOrWhiteSpace([string]$Config[$Key])) {
        return [string]$Config[$Key]
    }
    return $Default
}

function Get-RedmineApiKey {
    # Uu tien api-key.local.md ngay trong skill; neu chua co (chua setup rieng), fallback sang
    # api-key.local.md cua estimate-report (cung thu muc ~/.claude/skills, cung tai khoan Redmine)
    # thay vi bat user copy/nhan ban secret giua 2 skill -- giong cach redmine-kit fallback sang
    # ~/.cursor/skills/redmine-mcp/api-key.local.md.
    param(
        [string]$SkillRoot,
        [string]$ApiKeyFile = "api-key.local.md"
    )
    $keyPath = Join-Path $SkillRoot $ApiKeyFile
    if (-not (Test-Path $keyPath)) {
        $fallback = Join-Path (Split-Path $SkillRoot -Parent) "estimate-report\api-key.local.md"
        if (Test-Path $fallback) { $keyPath = $fallback }
        else {
            throw "Khong thay API key file: $keyPath (cung khong thay fallback $fallback). Tao file nay (da gitignore) chua Redmine API key trong code fence, vi du:`n``````n<API_KEY_CUA_BAN>`n``````"
        }
    }
    $content = Get-Content $keyPath -Raw -Encoding UTF8
    if ($content -match '```\s*\r?\n([^\r\n]+)\r?\n```') {
        return $Matches[1].Trim()
    }
    throw "Sai dinh dang API key trong $keyPath - boc key trong code fence triple-backtick."
}

function Get-RedmineHeaders {
    param([string]$ApiKey)
    return @{
        Accept              = "application/json"
        "X-Redmine-API-Key" = $ApiKey
    }
}

function Invoke-RedmineGet {
    param(
        [string]$RedmineUrl,
        [hashtable]$Headers,
        [string]$Path,
        [hashtable]$Query = @{}
    )
    $base = $RedmineUrl.TrimEnd('/')
    $qs = ($Query.GetEnumerator() | ForEach-Object {
        "{0}={1}" -f [uri]::EscapeDataString($_.Key), [uri]::EscapeDataString([string]$_.Value)
    }) -join '&'
    $url = if ($qs) { "$base$Path`?$qs" } else { "$base$Path" }
    return Invoke-RestMethod -Uri $url -Headers $Headers
}

function Get-RedmineAllIssues {
    # GET /issues.json phan trang tu dong, gop het ve 1 mang.
    param(
        [string]$RedmineUrl,
        [hashtable]$Headers,
        [hashtable]$Query
    )
    $all = @()
    $offset = 0
    $limit = 100
    do {
        $q = @{}
        foreach ($k in $Query.Keys) { $q[$k] = $Query[$k] }
        $q.limit = $limit
        $q.offset = $offset
        $resp = Invoke-RedmineGet -RedmineUrl $RedmineUrl -Headers $Headers -Path "/issues.json" -Query $q
        if ($resp.issues) { $all += $resp.issues }
        $total = [int]$resp.total_count
        $offset += $limit
    } while ($all.Count -lt $total)
    return $all
}

function Get-RedmineCustomFieldValue {
    param($Issue, [int]$FieldId)
    $f = $Issue.custom_fields | Where-Object { $_.id -eq $FieldId }
    if (-not $f) { return $null }
    return $f.value
}

function Test-RedmineTeamMatch {
    # So khop ma team (vd "DEV05") voi gia tri custom field "phu trach team"
    # (vd "DEV05<full-width colon>タム"). Dung [char]0xFF1A thay vi go thang ky tu full-width de
    # tranh loi encoding khi PowerShell 5.1 doc file .ps1 khong co BOM bang codepage he thong.
    param($Value, [string]$Team)
    if ([string]::IsNullOrWhiteSpace($Team)) { return $false }
    if ($null -eq $Value) { return $false }
    $fullWidthColon = [char]0xFF1A
    $splitChars = @(':', $fullWidthColon)
    $items = if ($Value -is [array]) { $Value } else { @($Value) }
    foreach ($item in $items) {
        $s = ([string]$item).Trim()
        if ([string]::IsNullOrWhiteSpace($s)) { continue }
        $idx = $s.IndexOfAny($splitChars)
        $code = if ($idx -ge 0) { $s.Substring(0, $idx).Trim() } else { $s }
        if ($code -ieq $Team) { return $true }
    }
    return $false
}

function Get-RedmineIssueRelations {
    # GET /issues/<id>.json?include=relations -- tra ve mang relation {id, issue_id, issue_to_id,
    # relation_type, delay}. Ca 2 chieu (issue_id/issue_to_id) co the la ticket goc tuy huong tao
    # quan he tren UI Redmine, nen goi Get-RedmineRelatedIssueId de lay dung id "phia ben kia".
    param(
        [string]$RedmineUrl,
        [hashtable]$Headers,
        [int]$IssueId
    )
    $resp = Invoke-RedmineGet -RedmineUrl $RedmineUrl -Headers $Headers -Path "/issues/$IssueId.json" -Query @{ include = 'relations' }
    if ($resp.issue.relations) { return @($resp.issue.relations) }
    return @()
}

function Get-RedmineRelatedIssueId {
    # Tu 1 relation object + id ticket goc, tra ve id "phia ben kia" cua quan he.
    param($Relation, [int]$FromIssueId)
    if ([int]$Relation.issue_id -eq $FromIssueId) { return [int]$Relation.issue_to_id }
    return [int]$Relation.issue_id
}

function Get-RedmineDescendantIssues {
    # BFS toan bo cay con/chau (khong gioi han do sau) cua 1 ticket, qua parent_id lap lai.
    # Tra ve mang issue object {id, subject, parent, spent_hours, ...} tuy Fields truyen vao.
    param(
        [string]$RedmineUrl,
        [hashtable]$Headers,
        [int]$ParentId,
        [string[]]$Fields = @('id', 'subject')
    )
    $result = [System.Collections.Generic.List[object]]::new()
    $visited = [System.Collections.Generic.HashSet[int]]::new()
    $queue = [System.Collections.Generic.Queue[int]]::new()
    $queue.Enqueue($ParentId)
    [void]$visited.Add($ParentId)

    while ($queue.Count -gt 0) {
        $current = $queue.Dequeue()
        $offset = 0
        do {
            $resp = Invoke-RedmineGet -RedmineUrl $RedmineUrl -Headers $Headers -Path "/issues.json" -Query @{
                parent_id = $current; status_id = '*'; limit = 100; offset = $offset
            }
            foreach ($child in $resp.issues) {
                $cid = [int]$child.id
                if (-not $visited.Contains($cid)) {
                    [void]$visited.Add($cid)
                    [void]$result.Add($child)
                    $queue.Enqueue($cid)
                }
            }
            $total = [int]$resp.total_count
            $offset += 100
        } while ($offset -lt $total)
    }
    return $result
}

function Get-RedmineDirectChildren {
    # Chi lay con TRUC TIEP (khong de quy) cua 1 ticket -- dung de xac dinh nhanh CodingPhase/Test.
    param(
        [string]$RedmineUrl,
        [hashtable]$Headers,
        [int]$ParentId
    )
    $resp = Invoke-RedmineGet -RedmineUrl $RedmineUrl -Headers $Headers -Path "/issues.json" -Query @{
        parent_id = $ParentId; status_id = '*'; limit = 100
    }
    if ($resp.issues) { return @($resp.issues) }
    return @()
}

function Get-RedmineTimeEntriesForIssue {
    # GET /time_entries.json?issue_id=<id>, phan trang tu dong.
    param(
        [string]$RedmineUrl,
        [hashtable]$Headers,
        [int]$IssueId
    )
    $all = @()
    $offset = 0
    do {
        $resp = Invoke-RedmineGet -RedmineUrl $RedmineUrl -Headers $Headers -Path "/time_entries.json" -Query @{
            issue_id = $IssueId; limit = 100; offset = $offset
        }
        if ($resp.time_entries) { $all += $resp.time_entries }
        $total = [int]$resp.total_count
        $offset += 100
    } while ($all.Count -lt $total)
    return $all
}

function Get-RedmineTimeEntriesForIssues {
    # Goi Get-RedmineTimeEntriesForIssue cho TUNG id trong danh sach (REST API Redmine khong ho
    # tro loc nhieu issue_id cung luc), CHI goi cho id co spent_hours > 0 (nguoi goi truyen kem
    # -SpentHoursById de bo qua phan lon ticket con/chau khong co gio log truc tiep, tranh goi
    # thua). Tra ve mang phang cac time entry (giu nguyen field user/spent_on cua Redmine).
    param(
        [string]$RedmineUrl,
        [hashtable]$Headers,
        [int[]]$IssueIds,
        [hashtable]$SpentHoursById
    )
    $all = [System.Collections.Generic.List[object]]::new()
    foreach ($id in $IssueIds) {
        $hours = if ($SpentHoursById -and $SpentHoursById.ContainsKey([string]$id)) { [decimal]$SpentHoursById[[string]$id] } else { 1 }
        if ($hours -le 0) { continue }
        foreach ($e in (Get-RedmineTimeEntriesForIssue -RedmineUrl $RedmineUrl -Headers $Headers -IssueId $id)) {
            [void]$all.Add($e)
        }
    }
    return $all
}
