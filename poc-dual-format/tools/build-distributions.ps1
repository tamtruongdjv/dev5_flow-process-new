<#
    build-distributions.ps1 — sinh 2 ban phan phoi tu guide/ (nguon goc duy nhat).

    - Ban Claude : poc-dual-format/claude-plugin/  (plugin + marketplace)
    - Ban Cursor : poc-dual-format/cursor/         (.mdc rules + file kem theo)

    KHONG sua gi trong guide/. Chay lai nhieu lan an toan (xoa & sinh lai output).

    Cach chay (tu root repo):
        & .\poc-dual-format\tools\build-distributions.ps1
        & .\poc-dual-format\tools\build-distributions.ps1 -Skills backend-test
#>
[CmdletBinding()]
param(
    # Mac dinh chi build 3 skill dai dien cho PoC. Truyen '*' de build toan bo guide/.
    [string[]] $Skills = @('dev5-flow-scaffold', 'backend-test', 'viet-viewpoint-testcase')
)

$ErrorActionPreference = 'Stop'

$repoRoot  = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$guideDir  = Join-Path $repoRoot 'guide'
$pocDir    = Join-Path $repoRoot 'poc-dual-format'
$claudeDir = Join-Path $pocDir 'claude-plugin'
$cursorDir = Join-Path $pocDir 'cursor'

# Duong dan ma ban Cursor dat file kem theo (references/, scripts/) tinh tu root repo code.
$cursorAssetBase = '.cursor/dev5-flow'

# globs cho tung skill: mo file khop pattern la rule tu bat. Khong khai = khong auto-attach theo file.
$globsMap = @{
    'backend-test'           = '**/service-*/**/*.java, **/*Test.java'
    'backend-implementation' = '**/service-*/**/*.java, **/protobuf/**/*.proto'
    'code-impact-analysis'   = '**/protobuf/**/*.proto, **/lib-*/**'
    'drjoy-at-fe-ticket'     = 'src/app/pages/at/**, src/app/models/at/**'
}

function Get-SkillFrontmatter {
    param([string] $SkillMdPath)

    $lines = Get-Content -LiteralPath $SkillMdPath -Encoding UTF8
    if ($lines[0].Trim() -ne '---') { throw "Thieu frontmatter: $SkillMdPath" }

    $end = 1
    while ($end -lt $lines.Count -and $lines[$end].Trim() -ne '---') { $end++ }
    $fm = $lines[1..($end - 1)]

    $name = $null
    $desc = $null

    for ($i = 0; $i -lt $fm.Count; $i++) {
        $line = $fm[$i]

        if ($line -match '^name:\s*(.+?)\s*$') { $name = $Matches[1]; continue }

        if ($line -match '^description:\s*(.*)$') {
            $head = $Matches[1].Trim()
            if ($head -match '^[>|]') {
                # block scalar: gom cac dong thut le tiep theo
                $buf = @()
                $j = $i + 1
                while ($j -lt $fm.Count -and ($fm[$j] -match '^\s+\S' -or $fm[$j].Trim() -eq '')) {
                    $buf += $fm[$j].Trim()
                    $j++
                }
                $desc = ($buf -join ' ').Trim()
                $i = $j - 1
            } else {
                $desc = $head
            }
        }
    }

    if (-not $name) { throw "Thieu 'name' trong frontmatter: $SkillMdPath" }
    if (-not $desc) { throw "Thieu 'description' trong frontmatter: $SkillMdPath" }

    # .mdc frontmatter la YAML 1 dong -> khong duoc chua xuong dong; rut gon khoang trang.
    $desc = ($desc -replace '\s+', ' ').Trim()
    # description dai lam nhieu context moi phien -> cat o cau dau + cau thu 2 neu con ngan.
    if ($desc.Length -gt 400) { $desc = $desc.Substring(0, 397).TrimEnd() + '...' }

    [pscustomobject]@{ Name = $name; Description = $desc }
}

function Convert-BodyToCursor {
    param([string] $Body, [string] $SkillName)

    $assetRoot = "$cursorAssetBase/$SkillName"

    # 1. Link markdown toi file trong chinh skill -> @duong-dan-tu-root (cu phap tham chieu cua Cursor).
    #    [text](references/x.md) / [text](scripts/y.ps1) / [text](plan-template.md)
    $Body = [regex]::Replace($Body, '\[([^\]]+)\]\((?!https?://|\.\./|#)([^)]+)\)', {
        param($m)
        $target = $m.Groups[2].Value
        "$($m.Groups[1].Value) (@$assetRoot/$target)"
    })

    # 2. Link sang skill khac ../<skill>/SKILL.md -> nhac ten rule (@<skill>), Cursor goi tay duoc.
    $Body = [regex]::Replace($Body, '\[([^\]]+)\]\(\.\./([^/)]+)/SKILL\.md\)', {
        param($m) "$($m.Groups[1].Value) (@$($m.Groups[2].Value))"
    })

    # 3. Link sang file khac cua skill anh em ../<skill>/<path>
    $Body = [regex]::Replace($Body, '\[([^\]]+)\]\(\.\./([^)]+)\)', {
        param($m) "$($m.Groups[1].Value) (@$cursorAssetBase/$($m.Groups[2].Value))"
    })

    # 4. Duong dan script hardcode theo layout Claude -> layout Cursor.
    $Body = $Body -replace '~/\.claude/skills/', "$cursorAssetBase/"

    $Body
}

function Copy-SkillFolder {
    param([string] $Source, [string] $Destination, [switch] $RewriteClaudePluginRoot)

    New-Item -ItemType Directory -Force -Path $Destination | Out-Null
    Copy-Item -Path (Join-Path $Source '*') -Destination $Destination -Recurse -Force

    if ($RewriteClaudePluginRoot) {
        # Ban plugin: skill khong con nam o ~/.claude/skills/ nua.
        Get-ChildItem -Path $Destination -Recurse -File -Include *.md, *.ps1 | ForEach-Object {
            $text = Get-Content -LiteralPath $_.FullName -Raw -Encoding UTF8
            if ($text -match '~/\.claude/skills/') {
                $new = $text -replace '~/\.claude/skills/', '${CLAUDE_PLUGIN_ROOT}/skills/'
                [System.IO.File]::WriteAllText($_.FullName, $new, (New-Object System.Text.UTF8Encoding($false)))
            }
        }
    }
}

# ---------- chuan bi output ----------

foreach ($d in @($claudeDir, $cursorDir)) {
    if (Test-Path $d) { Remove-Item -Recurse -Force $d }
}

$pluginSkillsDir = Join-Path $claudeDir 'plugins\dev5-flow\skills'
$cursorRulesDir  = Join-Path $cursorDir 'rules'
$cursorAssetDir  = Join-Path $cursorDir 'dev5-flow'

foreach ($d in @($pluginSkillsDir, $cursorRulesDir, $cursorAssetDir)) {
    New-Item -ItemType Directory -Force -Path $d | Out-Null
}

if ($Skills -contains '*') {
    $Skills = Get-ChildItem -Directory $guideDir | Select-Object -ExpandProperty Name
}

$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$built = @()

foreach ($skill in $Skills) {
    $srcDir     = Join-Path $guideDir $skill
    $skillMd    = Join-Path $srcDir 'SKILL.md'

    if (-not (Test-Path $skillMd)) {
        Write-Warning "Bo qua '$skill' — khong co SKILL.md"
        continue
    }

    $meta = Get-SkillFrontmatter -SkillMdPath $skillMd
    Write-Host "--- $skill"

    # ----- ban Claude: copy nguyen skill vao plugin -----
    Copy-SkillFolder -Source $srcDir -Destination (Join-Path $pluginSkillsDir $skill) -RewriteClaudePluginRoot
    Write-Host "    claude : plugins/dev5-flow/skills/$skill/"

    # ----- ban Cursor: file kem theo + rule .mdc -----
    Copy-SkillFolder -Source $srcDir -Destination (Join-Path $cursorAssetDir $skill)
    Remove-Item -LiteralPath (Join-Path $cursorAssetDir "$skill\SKILL.md") -Force  # noi dung da nam trong .mdc

    $raw  = Get-Content -LiteralPath $skillMd -Raw -Encoding UTF8
    $body = ($raw -split '(?m)^---[ \t]*\r?$', 3)[2].TrimStart("`r", "`n")
    $body = Convert-BodyToCursor -Body $body -SkillName $skill

    $globs = $globsMap[$skill]
    $mdc   = @()
    $mdc  += '---'
    $mdc  += "description: $($meta.Description)"
    $mdc  += "globs: $globs"
    $mdc  += 'alwaysApply: false'
    $mdc  += '---'
    $mdc  += ''
    $mdc  += $body

    $mdcPath = Join-Path $cursorRulesDir "$skill.mdc"
    [System.IO.File]::WriteAllText($mdcPath, ($mdc -join "`n"), $utf8NoBom)
    Write-Host "    cursor : rules/${skill}.mdc + dev5-flow/$skill/"

    $built += $skill
}

# ---------- file cau hinh plugin ----------

$marketplace = [ordered]@{
    name    = 'dev5-flow'
    owner   = [ordered]@{ name = 'Dev5'; email = 'tam.truong@drjoy.jp' }
    plugins = @(
        [ordered]@{
            name        = 'dev5-flow'
            source      = './plugins/dev5-flow'
            description = 'Bo skill pipeline BA -> Dev -> Test cua team Dev5 (module Attendance)'
        }
    )
}
$mpDir = Join-Path $claudeDir '.claude-plugin'
New-Item -ItemType Directory -Force -Path $mpDir | Out-Null
[System.IO.File]::WriteAllText(
    (Join-Path $mpDir 'marketplace.json'),
    ($marketplace | ConvertTo-Json -Depth 6),
    $utf8NoBom)

$plugin = [ordered]@{
    name        = 'dev5-flow'
    description = 'Skill pipeline BA/Dev/Test Dev5 — Attendance'
    version     = '0.1.0'
}
$plDir = Join-Path $claudeDir 'plugins\dev5-flow\.claude-plugin'
New-Item -ItemType Directory -Force -Path $plDir | Out-Null
[System.IO.File]::WriteAllText(
    (Join-Path $plDir 'plugin.json'),
    ($plugin | ConvertTo-Json -Depth 6),
    $utf8NoBom)

Write-Host ''
Write-Host "XONG: $($built.Count) skill -> ban Claude + ban Cursor"
Write-Host "  claude-plugin/  (marketplace.json + plugin.json + skills)"
Write-Host "  cursor/         (rules/*.mdc + dev5-flow/<skill>/)"
