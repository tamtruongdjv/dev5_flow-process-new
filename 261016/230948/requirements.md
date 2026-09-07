# Requirements — Redmine #230948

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
<th width="4%">ID</th>
<th width="58%">内容/Description</th>
<th width="8%">優先度<br>Priority</th>
<th width="10%">状態<br>Status</th>
<th width="12%">備考<br>Notes</th>
<th width="8%">記入日</th>
</tr>
</thead>
<tbody>
<tr>
<td width="4%">1</td>
<td width="58%" style="vertical-align:middle"><strong>AT0026 申請種類 (setting loại request)</strong><br><br><strong>Hiện tại:</strong><br>• Tab 「その他」 hiển thị danh sách lý do request その他, mỗi bản ghi setting được các thông tin: bật/tắt, code, 休暇名 (tên lý do nghỉ master), đơn vị thời gian cho phép (終日 / 半日 / 時間 / 分), 扱い (Paid type), 雇用形態 (workform), thứ tự hiển thị<br>• Không có setting nào chặn request その他 khi trùng thời gian với request nghỉ — 2 loại request này hiện được xử lý độc lập<br><br><strong>Update:</strong><br>• Thêm checkbox 「休暇申請と重複時申請不可」 vào tab 「その他」 của AT0026<br>&nbsp;&nbsp;• Default = OFF (giữ nguyên hành vi hiện tại cho các bệnh viện không dùng)<br>&nbsp;&nbsp;• Vị trí checkbox trên MH và phạm vi áp dụng (từng lý do その他 hay toàn bộ tab 「その他」) chờ chốt Q1<br>• Khi checkbox = ON, request その他 của lý do tương ứng bắt buộc phải nhập thời gian — chi tiết đơn vị thời gian được phép chờ chốt Q2<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện (setting bật riêng theo bệnh viện, đối tượng yêu cầu là 北海道大学病院)</td>
<td width="8%">High</td>
<td width="10%">In Progress</td>
<td width="12%">Chờ design Figma từ phía JP</td>
<td width="8%">2026/09/07</td>
</tr>
<tr>
<td width="4%">2</td>
<td width="58%" style="vertical-align:middle"><strong>AT0024E その他申請 (request その他)</strong><br><br><strong>Hiện tại:</strong><br>• User tạo request その他, chọn lý do rồi nhập thời gian theo đơn vị được setting ở AT0026 cho lý do đó<br>• Khi submit, hệ thống chỉ check trùng thời gian với các request その他 và chấm công của chính user — <strong>không</strong> check với request nghỉ<br>&nbsp;&nbsp;• Vì vậy cùng một khoảng thời gian có thể tồn tại đồng thời 1 request nghỉ và 1 request その他<br>• (Tham khảo — đã release, ticket này không sửa) Với request nghỉ, khi ngày đang chọn đã có request nghỉ khác thì popup 「すでに休暇申請されているため、申請できません。」 hiển thị và không thể request<br><br><strong>Update:</strong><br>• Khi setting 「休暇申請と重複時申請不可」 = ON, bắt buộc nhập thời gian cho request その他 — không cho submit khi thời gian để trống<br>• Khi setting = ON, lúc submit thực hiện check trùng thời gian với request nghỉ đã có của chính user trong cùng khoảng thời gian; có trùng thì hiển thị popup và không cho request<br>&nbsp;&nbsp;• Trạng thái request nghỉ được tính là trùng (request new / request approve) chờ chốt Q4<br>&nbsp;&nbsp;• Text popup chờ chốt Q3<br>• Khi setting = OFF, giữ nguyên hành vi hiện tại<br>• Áp dụng cho cả request hộ (代理申請) vì cùng dùng luồng tạo request của AT0024E<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện (setting bật riêng theo bệnh viện, đối tượng yêu cầu là 北海道大学病院)</td>
<td width="8%">High</td>
<td width="10%">In Progress</td>
<td width="12%"></td>
<td width="8%">2026/09/07</td>
</tr>
<tr>
<td width="4%">3</td>
<td width="58%" style="vertical-align:middle"><strong>AT0024B 休暇申請 (request nghỉ)</strong><br><strong>AT0024F 休暇申請 (request nghỉ, mở từ AT0001)</strong><br><br><strong>Hiện tại:</strong><br>• Khi submit request nghỉ, hệ thống check trùng thời gian với request nghỉ đã có của chính user; có trùng thì hiển thị popup 「すでに休暇申請されているため、申請できません。」 và không thể request<br>• Việc check này <strong>chỉ</strong> so với request nghỉ — request その他 đã có trong cùng khoảng thời gian không bị coi là trùng<br><br><strong>Update:</strong><br>• Khi setting 「休暇申請と重複時申請不可」 = ON, lúc submit request nghỉ thực hiện thêm check trùng thời gian với request その他 đã có của chính user; có trùng thì hiển thị popup và không cho request<br>&nbsp;&nbsp;• Chiều check này áp dụng đúng với các lý do その他 đang bật setting — lý do その他 đang OFF thì không tính là trùng<br>&nbsp;&nbsp;• Text popup chờ chốt Q3<br>• Kết quả cuối: dù request nghỉ hay request その他 được gửi trước, khi trùng thời gian thì request gửi sau đều bị chặn<br>• Áp dụng cho cả request hộ (代理申請)<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện (setting bật riêng theo bệnh viện, đối tượng yêu cầu là 北海道大学病院)</td>
<td width="8%">High</td>
<td width="10%">In Progress</td>
<td width="12%"></td>
<td width="8%">2026/09/07</td>
</tr>
</tbody>
</table>

## 2. Reference Documents

<table style="width:100%; table-layout:fixed; border-collapse:collapse">
<colgroup>
  <col style="width:5%" />
  <col style="width:55%" />
  <col style="width:28%" />
  <col style="width:12%" />
</colgroup>
<thead>
<tr>
<th width="5%">#</th>
<th width="55%">URL</th>
<th width="28%">備考/Notes</th>
<th width="12%">記入日</th>
</tr>
</thead>
<tbody>
<tr>
<td width="5%">1</td>
<td width="55%">https://redmine.famishare.jp/issues/230948</td>
<td width="28%">Ticket Redmine gốc</td>
<td width="12%">2026/09/07</td>
</tr>
<tr>
<td width="5%">2</td>
<td width="55%">(chưa có)</td>
<td width="28%">Design Figma AT0026 — chờ phía JP đính kèm</td>
<td width="12%">2026/09/07</td>
</tr>
</tbody>
</table>
