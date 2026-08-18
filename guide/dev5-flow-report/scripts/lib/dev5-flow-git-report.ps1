# Include thang lib dung chung cua dev5-flow-scaffold (Find-Dev5TicketFolder,
# Get-Dev5GhFolderChildren, Get-Dev5GhFileSha, Write-Dev5GhFile) - dung ban tren
# may nay, khong copy lai logic (dung theo huong dan trong guide/CLAUDE.md cua repo
# dev5-flow-process: cac skill khac chi can dot-source, khong "goi sang skill").
. "$HOME/.claude/skills/dev5-flow-scaffold/scripts/lib/dev5-flow-git.ps1"

$Dev5StageFiles = [ordered]@{
    BA   = 'requirements.md'
    Dev  = 'investigation.md'
    Test = 'testcases.md'
}

function Get-Dev5TicketStage {
    # Doc 1 folder ticket (<sprint>/<ticket_id>) va tra ve trang thai tung stage:
    # 'Xong' neu file stage ton tai ben canh .gitkeep, 'Chua co' neu khong.
    # Overall: Hoan tat (ca 3 xong) / Dang lam (1-2 xong) / Chua bat dau (chi co .gitkeep).
    param(
        [Parameter(Mandatory = $true)][string]$Owner,
        [Parameter(Mandatory = $true)][string]$Repo,
        [Parameter(Mandatory = $true)][string]$TicketPath
    )
    $children = Get-Dev5GhFolderChildren -Owner $Owner -Repo $Repo -Path $TicketPath
    $names = $children | ForEach-Object { $_.name }

    $result = [ordered]@{}
    $doneCount = 0
    foreach ($stage in $Dev5StageFiles.Keys) {
        $fileName = $Dev5StageFiles[$stage]
        if ($names -contains $fileName) {
            $result[$stage] = 'Xong'
            $doneCount++
        } else {
            $result[$stage] = 'Chua co'
        }
    }

    if ($doneCount -eq $Dev5StageFiles.Count) {
        $result.Overall = 'Hoan tat'
    } elseif ($doneCount -eq 0) {
        $result.Overall = 'Chua bat dau'
    } else {
        $result.Overall = 'Dang lam'
    }

    return [PSCustomObject]$result
}
