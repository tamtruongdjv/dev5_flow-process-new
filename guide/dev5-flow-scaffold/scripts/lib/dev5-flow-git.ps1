# Shared helpers to read/write files in repo dr-joy/dev5-flow-process via `gh api`.
# Dung chung cho scaffold script (dev5-flow-scaffold), skill BA/Dev/Test ghi output
# (requirements.md / investigation.md / testcases.md...), va skill doc bao cao
# (dev5-flow-report) - khong dung git clone, chi gh CLI.

function Get-Dev5GhFolderChildren {
    # Liet ke truc tiep con cua 1 thu muc (khong de quy) qua GitHub contents API.
    # Tra ve mang [] rong neu path khong ton tai hoac khong phai thu muc.
    param(
        [Parameter(Mandatory = $true)][string]$Owner,
        [Parameter(Mandatory = $true)][string]$Repo,
        [Parameter(Mandatory = $true)][string]$Path
    )
    $json = gh api "repos/$Owner/$Repo/contents/$Path" 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $json) { return @() }
    $items = $json | ConvertFrom-Json
    if ($items -isnot [array]) { return @() }
    return $items
}

function Find-Dev5TicketFolder {
    param(
        [Parameter(Mandatory = $true)][string]$Owner,
        [Parameter(Mandatory = $true)][string]$Repo,
        [Parameter(Mandatory = $true)][int]$TicketId
    )
    $defaultBranch = (gh api "repos/$Owner/$Repo" --jq '.default_branch') 2>$null
    if (-not $defaultBranch) { return $null }
    $treeJson = gh api "repos/$Owner/$Repo/git/trees/$defaultBranch`?recursive=1" 2>$null
    if (-not $treeJson -or $LASTEXITCODE -ne 0) { return $null }
    $tree = $treeJson | ConvertFrom-Json
    $match = $tree.tree | Where-Object {
        $_.type -eq 'tree' -and ($_.path -split '/')[-1] -eq "$TicketId"
    } | Select-Object -First 1
    if ($match) { return $match.path }
    return $null
}

function Get-Dev5GhFileSha {
    # Tra ve $null neu file chua ton tai (tao moi), hoac sha hien tai neu da co (update).
    param(
        [Parameter(Mandatory = $true)][string]$Owner,
        [Parameter(Mandatory = $true)][string]$Repo,
        [Parameter(Mandatory = $true)][string]$Path
    )
    $json = gh api "repos/$Owner/$Repo/contents/$Path" 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $json) { return $null }
    return ($json | ConvertFrom-Json).sha
}

function Write-Dev5GhFile {
    # Tao moi hoac update file qua GitHub contents API. Neu file da ton tai ma khong truyen
    # -Sha, se tu doc sha moi nhat truoc khi PUT - tranh conflict/ghi de mat noi dung nguoi khac.
    param(
        [Parameter(Mandatory = $true)][string]$Owner,
        [Parameter(Mandatory = $true)][string]$Repo,
        [Parameter(Mandatory = $true)][string]$Path,
        [Parameter(Mandatory = $true)][string]$Content,
        [Parameter(Mandatory = $true)][string]$Message,
        [string]$Sha
    )
    if (-not $Sha) {
        $Sha = Get-Dev5GhFileSha -Owner $Owner -Repo $Repo -Path $Path
    }
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($Content)
    $b64 = [Convert]::ToBase64String($bytes)

    if ($Sha) {
        gh api "repos/$Owner/$Repo/contents/$Path" -X PUT -f message="$Message" -f content="$b64" -f sha="$Sha" | Out-Null
    }
    else {
        gh api "repos/$Owner/$Repo/contents/$Path" -X PUT -f message="$Message" -f content="$b64" | Out-Null
    }
}
