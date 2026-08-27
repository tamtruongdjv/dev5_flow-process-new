# Day file bao cao cycle time (da ghi boi cycle-time-report.ps1) len GitHub, mac dinh vao repo
# dr-joy/dev5-flow-process, duoi <version>/reports/ -- cung cap "sprint" da co san trong repo do
# (xem dev5-flow-scaffold) de nguoi khac tra cuu chung mot cho, khong lac ra repo/thu muc rieng.
#
# Vi du (tu thu muc skill):
#   & .\scripts\push-report-to-github.ps1 -Version 260821 `
#       -LocalMarkdown .\data\reports\260821-cycle-time.md `
#       -LocalHtml .\data\reports\260821-cycle-time.html
#
# Doi repo/owner/path neu can dung noi khac -- KHONG hard-code rieng cho 1 lan chay, script
# nay dung lai duoc cho moi version/target sau nay.

param(
    [Parameter(Mandatory = $true)][string]$Version,
    [Parameter(Mandatory = $true)][string]$LocalMarkdown,
    [string]$LocalHtml,
    [string]$Owner = 'dr-joy',
    [string]$Repo = 'dev5-flow-process',
    [string]$RepoBasePath,
    [string]$Branch,
    [string]$CommitMessage
)

. "$PSScriptRoot\lib\github-push.ps1"

if (-not $RepoBasePath) { $RepoBasePath = "$Version/reports" }
if (-not $CommitMessage) { $CommitMessage = "cycle-time-report: cap nhat bao cao $Version" }

if (-not (Test-Path $LocalMarkdown)) {
    Write-Error "Khong tim thay file markdown: $LocalMarkdown"
    exit 1
}

$mdName = Split-Path -Leaf $LocalMarkdown
$mdPath = "$RepoBasePath/$mdName"
$mdResult = Push-FileToGitHub -Owner $Owner -Repo $Repo -Path $mdPath -LocalFilePath $LocalMarkdown `
    -Message $CommitMessage -Branch $Branch
$verb = if ($mdResult.was_update) { 'Cap nhat' } else { 'Tao moi' }
Write-Host "$verb : $($mdResult.html_url)" -ForegroundColor Green

if ($LocalHtml) {
    if (-not (Test-Path $LocalHtml)) {
        Write-Warning "Khong tim thay file html: $LocalHtml -- bo qua, chi day markdown."
    } else {
        $htmlName = Split-Path -Leaf $LocalHtml
        $htmlPath = "$RepoBasePath/$htmlName"
        $htmlResult = Push-FileToGitHub -Owner $Owner -Repo $Repo -Path $htmlPath -LocalFilePath $LocalHtml `
            -Message $CommitMessage -Branch $Branch
        $verb2 = if ($htmlResult.was_update) { 'Cap nhat' } else { 'Tao moi' }
        Write-Host "$verb2 : $($htmlResult.html_url)" -ForegroundColor Green
    }
}
