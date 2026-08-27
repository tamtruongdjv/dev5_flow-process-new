# Requirements — Redmine #273969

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
<td width="58%" style="width:58%; vertical-align:middle"><strong>AT0073 帳票作成 (tạo report) — 休暇簿 (Dayoff Report)</strong><br><br><strong>Hiện tại:</strong><br>• Tại AT0051 (休暇履歴, lịch sử nghỉ), khi convert 1 phần quỹ ngày sang giờ rồi xóa bản ghi giờ đó qua button <code>×</code>: phần giờ còn lại chưa tiêu thụ của ngày đã convert sẽ bị xóa bỏ luôn (không hoàn lại thành ngày nghỉ gốc)<br>• AT0051 và AT0049 hiển thị quỹ còn lại bằng cách cộng trừ trực tiếp trên từng bản ghi — nên phản ánh đúng ngay sau khi xóa<br>• 休暇簿 (AT0073) không dùng cách tính toán giống AT0051, mà tính lại quỹ từ đầu (lấy số ngày/giờ được cấp ban đầu rồi trừ dần theo lịch sử request đã approve) — khi phần giờ còn lại của bản ghi convert bị xóa, cách tính lại này sẽ cho ra con số khác với AT0051/AT0049<br><br><strong>Update:</strong><br>• Sửa logic tính quỹ còn lại khi tạo 休暇簿 (cả 3 options 休暇簿 (Dayoff Report)／休暇簿（成育医療研究センター）／休暇簿（東京大学）) để phản ánh đúng phần đã xóa từ bản ghi convert sang giờ tại AT0051, khớp với quỹ còn lại đang hiển thị trên AT0051/AT0049<br>• Không đổi thao tác/cảnh báo khi xóa tại AT0051<br>• Không đổi cách tính quỹ còn lại tại AT0051/AT0049 (đã đúng, chỉ 休暇簿 cần sửa)<br>• Thêm bản ghi xóa quỹ convert vào 休暇簿 (Dayoff Report)<br>&nbsp;&nbsp;• Khoảng thời gian (niên độ) hiển thị dòng mới: cùng niên độ/period với 対象日 (target date) của bản ghi tiêu thụ quỹ convert tương ứng (không phải theo ngày xóa)<br>&nbsp;&nbsp;• Ví dụ: quỹ năm 10 ngày, convert 1 ngày ra 8:00, đã tiêu thụ 2:00 (còn 9 ngày 6:00), xóa nốt 6:00 còn dư → report thêm 1 dòng xóa 6:00 ở cuối danh sách của niên độ chứa bản ghi tiêu thụ 2:00 tương ứng, phía trên bản ghi thu hồi<br>&nbsp;&nbsp;• Text hiển thị ở 備考 (ghi chú): <code>{ngày convert}に時間へ変換した分を削除（số giờ đã xóa）</code> — vd. <code>2026/08/25に時間に変換した分を削除（6時間）</code><br>&nbsp;&nbsp;• Ngày tháng và phân loại (区分 (daytype)) của dòng mới để trống — giống bản ghi thu hồi<br>&nbsp;&nbsp;• Riêng tên lý do nghỉ (休暇名) của dòng mới giữ nguyên tên lý do nghỉ của bản ghi convert đó, không để trống (để trống thì dòng không hiển thị được trên report)<br>• Áp dụng cả cho bản ghi convert sinh từ quỹ đã 失効 (thu hồi) (case #259356 quỹ recovery): khi xóa, vẫn hiển thị theo đúng quy tắc ở trên, không đưa vào công thức tính quỹ còn lại<br>• Phần đã xóa của bản ghi convert năm trước: trừ vào cột 前年度繰越分 (ngày, giờ) để quỹ còn lại năm sau tính đúng khớp<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">Approved</td>
<td width="12%" style="width:12%; vertical-align:middle"></td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-08-14</td>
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
<td width="64%" style="width:64%; vertical-align:middle"><a href="https://redmine.famishare.jp/issues/191508">Ticket #191508</a></td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">2026-08-14</td>
<td width="20%" style="width:20%; vertical-align:middle">Ticket cũ mô tả cùng vấn đề (bản PDF), Pending — BA tự quyết xử lý #273969 là bản thay thế</td>
</tr>
<tr>
<td width="6%" style="width:6%; white-space:nowrap; vertical-align:middle">2</td>
<td width="64%" style="width:64%; vertical-align:middle"><a href="https://redmine.famishare.jp/issues/271545">Ticket #271545</a></td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">2026-08-14</td>
<td width="20%" style="width:20%; vertical-align:middle">Ticket estimate cho cùng nội dung</td>
</tr>
</tbody>
</table>
