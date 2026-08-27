# Requirements — Redmine #269855

## 1. Requirements

<table style="width:100%; table-layout:fixed; border-collapse:collapse">
<colgroup>
<col style="width:4%" />
<col style="width:58%" />
<col style="width:8%" />
<col style="width:10%" />
<col style="width:12%" />
<col style="width:8%" />
</colgroup>
<thead>
<tr>
<th width="4%" style="width:4%; white-space:nowrap">ID</th>
<th width="58%" style="width:58%">内容/Description</th>
<th width="8%" style="width:8%; white-space:nowrap">優先度</th>
<th width="10%" style="width:10%; white-space:nowrap">Status</th>
<th width="12%" style="width:12%">備考</th>
<th width="8%" style="width:8%; white-space:nowrap">記入日</th>
</tr>
</thead>
<tbody>
<tr>
<td width="4%" style="width:4%; white-space:nowrap; vertical-align:middle">1</td>
<td width="58%" style="width:58%; vertical-align:middle"><strong>AT0001 出勤簿 (Work Report)</strong><br><strong>AT0000 TOP</strong><br><br><strong>Hiện tại:</strong><br>• Tab <code>休暇残数</code> (quỹ còn lại): quỹ còn lại của từng loại nghỉ chỉ tính theo request approve, không trừ đi request new<br>• Tab <code>有給取得状況</code> (tình trạng nhận phép): <code>取得日数</code> (số ngày đã nghỉ)/<code>取得時間</code> (số giờ đã nghỉ) gộp chung cả request approve và request new thành 1 số duy nhất — kèm tooltip cảnh báo <code>※未承認の休暇申請も含まれております</code> (có bao gồm cả request nghỉ chưa approve)<br>• Cùng MH đã có mục <code>残業</code> (OT) <code>申請中／承認済</code> (request new／request approve) hiển thị tách riêng 2 số theo thứ tự request new trước／request approve sau (vd. <code>01:04/91:04</code>) — đây là mẫu format ticket muốn áp dụng cho 2 mục trên<br><br><strong>Update:</strong><br>• Tab <code>休暇残数</code>: mỗi loại nghỉ hiển thị 1 dòng, định dạng tùy loại nghỉ:<br>&nbsp;&nbsp;• Loại nghỉ chỉ có quỹ ngày: <code>X日（申請中：Y日）</code><br>&nbsp;&nbsp;• Loại nghỉ chỉ có quỹ giờ: <code>X時間（申請中：Y時間）</code><br>&nbsp;&nbsp;• Loại nghỉ có cả quỹ ngày và quỹ giờ: <code>X日+HH:MM（申請中：Y日+HH:MM）</code><br>&nbsp;&nbsp;Trong đó <code>X</code> = Quỹ còn lại hiện tại (đã tính theo request approve), <code>Y</code> = Số ngày/giờ đang request (request new, chưa approve) — áp dụng cho tất cả loại nghỉ hiển thị dưới tab này<br>• Thêm tooltip cạnh title <code>休暇残数</code>, nội dung: <code>「申請中」の日数は、承認後に残日数へ反映されます。</code><br>&nbsp;&nbsp;• Trường hợp tab <code>有給取得状況</code> không đủ điều kiện setting để hiển thị (chỉ còn <code>休暇残数</code>): MH hiện chưa có title <code>休暇残数</code> — thêm title này để đặt tooltip cạnh đó<br>• Số <code>申請中</code> (request new) hiển thị theo giá trị trước khi làm tròn, không áp dụng setting làm tròn (làm tròn chỉ xử lý tại thời điểm approve)<br>• Tab <code>有給取得状況</code>: tách <code>取得日数</code> (số ngày đã nghỉ)/<code>取得時間</code> (số giờ đã nghỉ) thành 2 số riêng theo thứ tự <code>申請中／承認済</code> (request new／request approve), không gộp chung 1 số như hiện tại<br>• Bỏ tooltip cảnh báo <code>※未承認の休暇申請も含まれております</code> (có bao gồm cả request nghỉ chưa approve) ở tab <code>有給取得状況</code> sau khi đã tách rõ 2 số<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">In Progress</td>
<td width="12%" style="width:12%; vertical-align:middle">Tham khảo link design. Dùng chung 1 logic backend với REQ 2 (Mobile)</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-08-14</td>
</tr>
<tr>
<td width="4%" style="width:4%; white-space:nowrap; vertical-align:middle">2</td>
<td width="58%" style="width:58%; vertical-align:middle"><strong>AP9014 出勤簿 (Work Report, Mobile) — bảng tổng quan tháng</strong><br><br><strong>Hiện tại:</strong><br>• Bảng <code>休暇残数</code> (quỹ còn lại, dạng bảng 3 cột): quỹ còn lại của từng loại nghỉ chỉ tính theo request approve, không trừ đi request new<br>• Mục <code>有給取得状況</code> (tình trạng nhận phép): <code>取得日数</code> (số ngày đã nghỉ)/<code>取得時間</code> (số giờ đã nghỉ) gộp chung cả request approve và request new thành 1 số duy nhất — kèm dòng cảnh báo <code>※未承認の休暇申請も含まれております</code> (có bao gồm cả request nghỉ chưa approve)<br>• Cùng MH đã có mục <code>残業</code> (OT) <code>申請中／承認済</code> (request new／request approve) hiển thị tách riêng 2 số theo thứ tự request new trước／request approve sau — đây là mẫu format ticket muốn áp dụng cho 2 mục trên (giống REQ 1)<br><br><strong>Update:</strong><br>• Bảng <code>休暇残数</code> (dạng bảng 3 cột): mỗi ô loại nghỉ hiển thị, định dạng tùy loại nghỉ:<br>&nbsp;&nbsp;• Loại nghỉ chỉ có quỹ ngày: <code>X日（申請中：Y日）</code><br>&nbsp;&nbsp;• Loại nghỉ chỉ có quỹ giờ: <code>X時間（申請中：Y時間）</code><br>&nbsp;&nbsp;• Loại nghỉ có cả quỹ ngày và quỹ giờ: <code>X日+HH:MM（申請中：Y日+HH:MM）</code><br>&nbsp;&nbsp;Trong đó <code>X</code> = Quỹ còn lại hiện tại (đã tính theo request approve), <code>Y</code> = Số ngày/giờ đang request (request new, chưa approve) — áp dụng cho tất cả loại nghỉ hiển thị trong bảng này<br>• Thêm 2 dòng hiển thị phía trên hàng "Tên lý do nghỉ" trong bảng quỹ còn lại: dòng title <code>休暇残数</code>, dòng dưới là text giải thích <code>「申請中」の日数は、承認後に残日数へ反映されます。</code><br>• Số <code>申請中</code> (request new) hiển thị theo giá trị trước khi làm tròn, không áp dụng setting làm tròn — giống REQ 1<br>• Mục <code>有給取得状況</code>: tách <code>取得日数</code> (số ngày đã nghỉ)/<code>取得時間</code> (số giờ đã nghỉ) thành 2 số riêng theo thứ tự <code>申請中／承認済</code> (request new／request approve), không gộp chung 1 số như hiện tại<br>• Bỏ dòng cảnh báo <code>※未承認の休暇申請も含まれております</code> (có bao gồm cả request nghỉ chưa approve) ở mục <code>有給取得状況</code> sau khi đã tách rõ 2 số<br>• Giữ nguyên layout tổng thể (1 màn cuộn dọc, xếp liên tiếp <code>残業</code>／<code>休暇残数</code>／<code>有給取得状況</code>, không tách tab như bản PC)<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">In Progress</td>
<td width="12%" style="width:12%; vertical-align:middle">Tham khảo link design. Dùng chung 1 logic backend với REQ 1 (Web)</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-08-17</td>
</tr>
</tbody>
</table>

## 2. Reference Documents

<table style="width:100%; table-layout:fixed; border-collapse:collapse">
<colgroup>
<col style="width:6%" />
<col style="width:64%" />
<col style="width:10%" />
<col style="width:20%" />
</colgroup>
<thead>
<tr>
<th width="6%" style="width:6%; white-space:nowrap">#</th>
<th width="64%" style="width:64%">URL</th>
<th width="10%" style="width:10%; white-space:nowrap">記入日</th>
<th width="20%" style="width:20%">Ghi chú</th>
</tr>
</thead>
<tbody>
<tr>
<td width="6%" style="width:6%; white-space:nowrap; vertical-align:middle">1</td>
<td width="64%" style="width:64%; vertical-align:middle"><a href="https://www.figma.com/design/rgi1b93CBrpV1Grbb8mU63/AT_%E5%8B%A4%E6%80%A0%E6%A9%9F%E8%83%BD_PC?node-id=15820-152198">AT0001 PC (mockup 休暇残数/有給取得状況)</a></td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">2026-08-26</td>
<td width="20%" style="width:20%; vertical-align:middle">Design Figma Web</td>
</tr>
<tr>
<td width="6%" style="width:6%; white-space:nowrap; vertical-align:middle">2</td>
<td width="64%" style="width:64%; vertical-align:middle"><a href="https://www.figma.com/design/oY3pvtk0bIOOtXLf0NIqoH/AP_%E5%8B%A4%E6%80%A0%E6%A9%9F%E8%83%BD_Mobile?node-id=1384-2560">AP9014 Mobile (mockup đầy đủ nhất, có cả 残業/休暇残数/有給取得状況)</a></td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">2026-08-26</td>
<td width="20%" style="width:20%; vertical-align:middle">Design Figma Mobile</td>
</tr>
<tr>
<td width="6%" style="width:6%; white-space:nowrap; vertical-align:middle">3</td>
<td width="64%" style="width:64%; vertical-align:middle"><a href="https://redmine.famishare.jp/issues/245819">Ticket #245819</a></td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">2026-08-14</td>
<td width="20%" style="width:20%; vertical-align:middle">Ticket tham chiếu do JP đính kèm trong #269855</td>
</tr>
</tbody>
</table>
