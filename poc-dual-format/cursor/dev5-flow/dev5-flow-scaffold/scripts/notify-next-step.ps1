# Sinh preview (plain + HTML) + POST TO + tu khoa tim bai cu, cho buoc "thong bao buoc tiep theo"
# trong pipeline BA -> Dev -> Test. Dung ngay sau khi write-ticket-output.ps1 push .md thanh cong.
#
# Script NAY KHONG tu goi MCP (khong co sha/session de goi drjoy-group-mcp tu PowerShell rieng le).
# No chi build san du lieu; Claude thuc hien toan bo phan MCP trong chat theo dung thu tu:
#
#   1. get-group-members(group_id: Dev5GroupId) -> loc fullName chua $MemberNameContains (BE/TE)
#      de ra to_user_office_user_ids.
#   2. search-content(keyword: $SearchKeyword, groupId: Dev5GroupId) HOAC get-group-articles
#      (groupId: Dev5GroupId) -> tim bai da co chua "[Ticket #<id>]".
#      - Co roi -> create-group-comment(article_id, contents, contents_formatted, to_user_office_user_ids)
#      - Chua co -> create-group-article(group_id, contents, contents_formatted, to_user_office_user_ids)
#   3. Truoc khi goi create-group-article/create-group-comment (khong co dryRun trong tool dang
#      load) -> LUON show contents/contentsFormatted/POST TO cho user trong chat, cho OK, roi moi post.
#      (Tuan theo hard rule cua skill dang-bai-group-drjoy: khong tu post khi chua duoc duyet.)

param(
    [Parameter(Mandatory = $true)][int]$TicketId,
    [Parameter(Mandatory = $true)][ValidateSet('BA', 'Dev', 'Test')][string]$CompletedRole,
    [Parameter(Mandatory = $true)][string]$FileName,
    [string]$RedmineUrl,
    [string]$GithubFileUrl,
    [string]$OutFile
)

# Group Dev5 co dinh - lay tu list-groups (drjoy-group-mcp), ten hien thi "【チーム】Dev5".
$Dev5GroupId = '-NmEOl2kmwNSu2LXDHif'

# Role vua xong -> (nhan noi dung buoc tiep theo, substring loc fullName member can TO).
# "BE" = tag Dev (backend) trong fullName (vd "Dao BE"), "TE" = tag Tester (vd "Hue Tester").
# BA xong -> ca Dev va Tester cung bat dau viec -> TO ca 2 substring.
$roleMap = @{
    'BA'   = @{ NextRoleLabel = 'Dev, Tester'; MemberNameContains = @('BE', 'TE') }
    'Dev'  = @{ NextRoleLabel = 'Tester'; MemberNameContains = @('TE') }
    'Test' = @{ NextRoleLabel = 'Dev'; MemberNameContains = @('BE') }
}

$map = $roleMap[$CompletedRole]

$plain = "[Ticket #$TicketId] $CompletedRole da hoan thanh - da push $FileName len dev5-flow-process.`n$($map.NextRoleLabel) vao lam buoc tiep theo nhe."
if ($RedmineUrl) { $plain += "`nTicket: $RedmineUrl" }
if ($GithubFileUrl) { $plain += "`nFile: $GithubFileUrl" }

$formatted = "<p><strong>[Ticket #$TicketId]</strong> $CompletedRole đã hoàn thành — đã push <code>$FileName</code> lên dev5-flow-process.</p><p>$($map.NextRoleLabel) vào làm bước tiếp theo nhé.</p>"
if ($RedmineUrl) { $formatted += "<p>Ticket: <a href=`"$RedmineUrl`">$RedmineUrl</a></p>" }
if ($GithubFileUrl) { $formatted += "<p>File: <a href=`"$GithubFileUrl`">$GithubFileUrl</a></p>" }

$payload = [ordered]@{
    groupId                = $Dev5GroupId
    memberNameContains     = $map.MemberNameContains
    searchKeywordForExisting = "[Ticket #$TicketId]"
    contents               = $plain
    contentsFormatted      = $formatted
}

$json = $payload | ConvertTo-Json -Depth 5

if ($OutFile) {
    $json | Out-File -FilePath $OutFile -Encoding utf8
    Write-Host "Da ghi preview payload: $OutFile"
}
else {
    Write-Host $json
}

Write-Host ""
Write-Host "=== Buoc tiep theo (Claude thuc hien trong chat qua drjoy-group-mcp) ==="
Write-Host "1. get-group-members(group_id: $Dev5GroupId) -> loc fullName chua: $($map.MemberNameContains -join ', ') -> to_user_office_user_ids."
Write-Host "2. Tim bai cu: search-content(keyword: '$($payload.searchKeywordForExisting)', groupId: $Dev5GroupId) hoac quet get-group-articles."
Write-Host "   - Da co bai -> dung create-group-comment(article_id, contents, contents_formatted, to_user_office_user_ids)."
Write-Host "   - Chua co -> dung create-group-article(group_id: $Dev5GroupId, contents, contents_formatted, to_user_office_user_ids)."
Write-Host "3. Show contents/contentsFormatted/POST TO cho user trong chat, cho OK, roi moi goi tool o buoc 2."
