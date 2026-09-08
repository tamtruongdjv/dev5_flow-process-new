# Ghi 1 file output (requirements.md / investigation.md / testcases.md...) vao dung
# folder ticket trong repo dev5-flow-process. Day la buoc cuoi cua workflow trong SKILL.md
# cua tung skill BA/Dev/Test - khong phai goi sang 1 skill khac, chi la 1 script include thang.
#
# Yeu cau may nhan su: gh CLI cai + `gh auth login` bang tai khoan co quyen write vao repo.
# Khong can Redmine API key - folder ticket phai da duoc scaffold san (dev5-flow-scaffold).

param(
    [Parameter(Mandatory = $true)][int]$TicketId,
    [Parameter(Mandatory = $true)][string]$FileName,
    [Parameter(Mandatory = $true)][string]$ContentPath,
    [string]$CommitMessage,
    [string]$Owner = 'dr-joy',
    [string]$Repo = 'dev5-flow-process'
)

. "$PSScriptRoot\lib\dev5-flow-git.ps1"

if (-not (Test-Path $ContentPath)) {
    throw "Khong tim thay file noi dung: $ContentPath"
}

$folder = Find-Dev5TicketFolder -Owner $Owner -Repo $Repo -TicketId $TicketId
if (-not $folder) {
    Write-Host "Chua co folder cho ticket #$TicketId trong repo $Owner/$Repo."
    Write-Host "Chay ensure-ticket-folder.ps1 -TicketId $TicketId -AutoCreate truoc, hoac confirm sprint thu cong."
    return
}

$relPath = "$folder/$FileName"
$content = Get-Content $ContentPath -Raw -Encoding UTF8
if (-not $CommitMessage) { $CommitMessage = "update: ticket #$TicketId - $FileName" }

$existingSha = Get-Dev5GhFileSha -Owner $Owner -Repo $Repo -Path $relPath
Write-Dev5GhFile -Owner $Owner -Repo $Repo -Path $relPath -Content $content -Message $CommitMessage -Sha $existingSha

if ($existingSha) {
    Write-Host "Da update: $relPath"
}
else {
    Write-Host "Da tao moi: $relPath"
}
