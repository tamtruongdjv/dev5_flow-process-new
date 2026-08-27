# Helper day 1 file len GitHub qua `gh api` contents endpoint (KHONG dung GitHub MCP -
# server do chi co tool doc, khong co tool ghi/tao file; cung KHONG dung `git clone` de tranh
# phai quan ly working copy). Cung pattern voi dev5-flow-scaffold/scripts/lib/dev5-flow-git.ps1,
# tach rieng vi cycle-time-report khong phu thuoc skill do (giu moi skill tu chua).

function Get-GitHubFileSha {
    <# Tra ve $null neu file chua ton tai (PUT se tao moi), hoac sha hien tai (PUT se update). #>
    param(
        [Parameter(Mandatory = $true)][string]$Owner,
        [Parameter(Mandatory = $true)][string]$Repo,
        [Parameter(Mandatory = $true)][string]$Path,
        [string]$Branch
    )
    $ref = if ($Branch) { "?ref=$Branch" } else { '' }
    $json = gh api "repos/$Owner/$Repo/contents/$Path$ref" 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $json) { return $null }
    return ($json | ConvertFrom-Json).sha
}

function Push-FileToGitHub {
    <#
        Tao moi hoac update 1 file qua GitHub contents API (base64 + commit message).
        Neu file da co ma khong truyen -Sha, tu doc sha moi nhat truoc khi PUT -- tranh
        conflict/ghi de mat noi dung nguoi khac vua sua (dung "sai sha" se bi GitHub tu choi
        408/409, khong bao gio ghi de am tham).

        Dung --input (file JSON tam) thay vi -f content="<base64>" tren command line: base64
        cua file vai chuc KB (report .html co the vuot) da tung vuot gioi han do dai command
        line cua Windows.
    #>
    param(
        [Parameter(Mandatory = $true)][string]$Owner,
        [Parameter(Mandatory = $true)][string]$Repo,
        [Parameter(Mandatory = $true)][string]$Path,
        [Parameter(Mandatory = $true)][string]$LocalFilePath,
        [Parameter(Mandatory = $true)][string]$Message,
        [string]$Branch,
        [string]$Sha
    )
    if (-not (Test-Path $LocalFilePath)) {
        throw "Khong tim thay file local: $LocalFilePath"
    }
    # [System.IO.File] khong theo Set-Location cua PowerShell (dung Environment.CurrentDirectory
    # rieng) -- phai resolve ve full path truoc, khong thi ReadAllBytes bao loi "khong tim thay"
    # ngay ca khi Test-Path vua tra ve true.
    $LocalFilePath = (Resolve-Path -LiteralPath $LocalFilePath).ProviderPath
    if (-not $Sha) {
        $shaArgs = @{ Owner = $Owner; Repo = $Repo; Path = $Path }
        if ($Branch) { $shaArgs.Branch = $Branch }
        $Sha = Get-GitHubFileSha @shaArgs
    }

    $bytes = [System.IO.File]::ReadAllBytes($LocalFilePath)
    $b64 = [Convert]::ToBase64String($bytes)

    $body = [ordered]@{ message = $Message; content = $b64 }
    if ($Sha) { $body.sha = $Sha }
    if ($Branch) { $body.branch = $Branch }

    $tmpJson = [System.IO.Path]::GetTempFileName()
    try {
        $json = $body | ConvertTo-Json -Depth 5 -Compress
        # UTF8 KHONG BOM -- [System.Text.Encoding]::UTF8 mac dinh kem BOM, gh api --input parse
        # JSON that bai (HTTP 400 "Problems parsing JSON") vi BOM dung dau file.
        $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
        [System.IO.File]::WriteAllText($tmpJson, $json, $utf8NoBom)
        $result = gh api "repos/$Owner/$Repo/contents/$Path" -X PUT --input $tmpJson | ConvertFrom-Json
        return [pscustomobject]@{
            path = $Path; sha = $result.content.sha
            html_url = $result.content.html_url
            was_update = [bool]$Sha
        }
    }
    finally {
        Remove-Item $tmpJson -Force -ErrorAction SilentlyContinue
    }
}
