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
<td width="58%" style="width:58%; vertical-align:middle"><strong>AT0026 申請種類 (Cấu hình loại request)</strong><br><br><strong>Hiện tại:</strong><br>• AT0026 (申請種類 — Cấu hình loại request) cho phép Admin setting theo tháng cho từng request type: <code>残業</code> (OT), <code>研鑽</code> (Research), <code>休暇</code> (Nghỉ), <code>当直</code> (Trực), <code>休日出勤</code> (Đi làm ngày nghỉ), <code>事前残業</code> (Pre-OT), <code>その他</code> (Other)<br>• Option <code>その他</code> (Other) hiển thị danh sách lý do request (<code>申請項目</code>), mỗi lý do một dòng (vd. <code>出張</code> (công tác), <code>学会</code> (hội thảo), <code>外勤</code> (làm ngoài), <code>代償休息</code> (nghỉ bù interval)…)<br>• Mỗi lý do có icon bút mở popup <code>説明</code> (mô tả) chứa các checkbox setting riêng cho lý do đó, hiện có: <code>テキスト入力を必須にする</code> (Bắt buộc nhập comment), <code>ファイルの添付を必須にする</code> (Bắt buộc đính kèm file)<br>• Popup <code>説明</code> hiện chưa có checkbox chặn trùng thời gian với request <code>休暇</code> (Nghỉ)<br><br><strong>Update:</strong><br>• Thêm checkbox mới vào popup <code>説明</code> (mở qua icon bút) của từng lý do (<code>申請項目</code>) trong option <code>その他</code>: <code>休暇申請と重複時申請不可</code> (Không thể request khi trùng thời gian với request nghỉ phép) — default OFF<br>• Setting theo từng lý do (giống cơ chế setting <code>テキスト入力を必須にする</code> / <code>ファイルの添付を必須にする</code> hiện có) và theo tháng đang chỉnh sửa (giống cơ chế setting chung của AT0026)<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">Approved</td>
<td width="12%" style="width:12%; vertical-align:middle"></td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-09-18</td>
</tr>
<tr>
<td width="4%" style="width:4%; white-space:nowrap; vertical-align:middle">2</td>
<td width="58%" style="width:58%; vertical-align:middle"><strong>AT0024 申請 (tạo request)</strong><br><br><strong>Hiện tại:</strong><br>• Request <code>その他</code> (Other): giờ (start~end) hiện không bắt buộc nhập, trừ trường hợp lý do đang chọn đã bật <code>代償休息</code> (nghỉ bù interval) tại AT0026 — lúc đó giờ mới bắt buộc<br>• Request <code>その他</code> (Other) và request <code>休暇</code> (Nghỉ) hiện chưa có validate chặn khi trùng thời gian với nhau<br><br><strong>Update:</strong><br>• Khi lý do (<code>申請項目</code>) đang chọn trong request <code>その他</code> có bật checkbox <code>休暇申請と重複時申請不可</code> (Không thể request khi trùng thời gian với request nghỉ phép) tại AT0026:<br>&nbsp;&nbsp;• Request <code>その他</code> bắt buộc nhập giờ (start~end) trước khi gửi — áp dụng luôn, không phụ thuộc lý do có bật <code>代償休息</code> (nghỉ bù interval) hay không<br>&nbsp;&nbsp;• Khi gửi request <code>その他</code> với lý do này, hệ thống check thời gian trùng với request <code>休暇</code> (Nghỉ) hiện có của user — trùng thì chặn gửi<br>&nbsp;&nbsp;• Khi gửi request <code>休暇</code> (Nghỉ), hệ thống check thời gian trùng với request <code>その他</code> (Other) hiện có của user thuộc lý do đang bật checkbox này — trùng thì chặn gửi<br>&nbsp;&nbsp;• Không phân biệt loại nào (<code>休暇</code> hay <code>その他</code>) được gửi trước — request gửi sau bị chặn nếu trùng giờ<br>&nbsp;&nbsp;• Request "hiện có" dùng để check trùng bao gồm cả request new (<code>申請中</code>) và request approve (<code>承認済</code>)<br>&nbsp;&nbsp;• Khi request <code>休暇</code> đang check là loại <code>終日休</code>/<code>半日休</code> không có giờ cụ thể: lấy khung giờ plan inside (<code>勤務予定</code>/<code>所定時間</code>) của ngày đó làm giờ <code>休暇</code> để so sánh với giờ <code>その他</code><br>&nbsp;&nbsp;• Request dải ngày (<code>期間で指定</code>): check trùng theo từng ngày trong dải, đúng theo giờ:phút đã nhập của ngày đó<br>&nbsp;&nbsp;• MSG lỗi khi bị chặn:<br>&nbsp;&nbsp;&nbsp;&nbsp;• Đã có request <code>その他</code> trước, request <code>休暇</code> bị chặn: <code>指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。</code><br>&nbsp;&nbsp;&nbsp;&nbsp;• Đã có request <code>休暇</code> trước, request <code>その他</code> bị chặn: <code>指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。</code><br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">Approved</td>
<td width="12%" style="width:12%; vertical-align:middle"></td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-09-18</td>
</tr>
<tr>
<td width="4%" style="width:4%; white-space:nowrap; vertical-align:middle">3</td>
<td width="58%" style="width:58%; vertical-align:middle"><strong>AT0022 承認 (Approve)</strong><br><br><strong>Hiện tại:</strong><br>• AT0022 (承認 — Approve) cho Admin approve request<br>• Chưa có validate check trùng giờ giữa request <code>休暇</code> (Nghỉ) và <code>その他</code> (Other) tại thời điểm approve<br><br><strong>Update:</strong><br>• Khi Admin approve request <code>休暇</code> hoặc <code>その他</code> thuộc lý do (<code>申請項目</code>) đã bật checkbox <code>休暇申請と重複時申請不可</code> (Không thể request khi trùng thời gian với request nghỉ phép) tại AT0026:<br>&nbsp;&nbsp;• Hệ thống check trùng giờ với request <code>休暇</code>/<code>その他</code> khác hiện có của user (bao gồm cả request new và request approve) ngay tại thời điểm approve<br>&nbsp;&nbsp;• Áp dụng cho cả request đã tồn tại trước khi Admin bật checkbox tại AT0026 mà chưa được approve — không chỉ request tạo mới sau khi bật<br>&nbsp;&nbsp;• Phát hiện trùng giờ → chặn approve, hiển thị MSG lỗi tương ứng: đã có request <code>その他</code> trước → <code>指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。</code>; đã có request <code>休暇</code> trước → <code>指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。</code><br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">Approved</td>
<td width="12%" style="width:12%; vertical-align:middle"></td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-09-18</td>
</tr>
<tr>
<td width="4%" style="width:4%; white-space:nowrap; vertical-align:middle">4</td>
<td width="58%" style="width:58%; vertical-align:middle"><strong>AP9005 その他｜休暇 申請 (Mobile)</strong><br><br><strong>Hiện tại:</strong><br>• AP9005 (tạo request <code>その他</code>/<code>休暇</code> trên Mobile, tương ứng AT0024) hiện chưa có validate chặn khi trùng thời gian giữa request <code>その他</code> (Other) và <code>休暇</code> (Nghỉ)<br><br><strong>Update:</strong><br>• Áp dụng cùng logic validate tương tự màn AT0024 cho request <code>その他</code>/<code>休暇</code> tạo trên Mobile:<br>&nbsp;&nbsp;• Request <code>その他</code> bắt buộc nhập giờ (start~end) khi lý do đang chọn có bật checkbox <code>休暇申請と重複時申請不可</code> tại AT0026<br>&nbsp;&nbsp;• Check trùng giờ 2 chiều giữa request <code>その他</code> và <code>休暇</code>, bao gồm cả request new (<code>申請中</code>) và request approve (<code>承認済</code>), không phân biệt loại nào gửi trước<br>&nbsp;&nbsp;• Khi request <code>休暇</code> là <code>終日休</code>/<code>半日休</code>: lấy khung giờ plan inside của ngày đó làm giờ <code>休暇</code> để so sánh<br>&nbsp;&nbsp;• Request dải ngày: check trùng theo từng ngày trong dải, đúng theo giờ:phút đã nhập<br>&nbsp;&nbsp;• MSG lỗi khi bị chặn: đã có request <code>その他</code> trước → <code>指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。</code>; đã có request <code>休暇</code> trước → <code>指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。</code><br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">Approved</td>
<td width="12%" style="width:12%; vertical-align:middle">Dùng chung logic validate với AT0024 (REQ 2)</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-09-18</td>
</tr>
</tbody>
</table>

## 2. Reference Documents

<table style="width:100%; table-layout:fixed; border-collapse:collapse">
<colgroup>
<col style="width:4%" />
<col style="width:54%" />
<col style="width:26%" />
<col style="width:16%" />
</colgroup>
<thead>
<tr>
<th width="4%" style="width:4%; white-space:nowrap">#</th>
<th width="54%" style="width:54%">URL</th>
<th width="26%" style="width:26%">備考/Notes</th>
<th width="16%" style="width:16%; white-space:nowrap">記入日</th>
</tr>
</thead>
<tbody>
<tr>
<td style="white-space:nowrap; vertical-align:middle">1</td>
<td style="vertical-align:middle"><a href="https://docs.google.com/spreadsheets/d/1WkmM4cJAyqtY3dyKsnYPOSZvT88f5vumgzKVIEzYibs/edit?usp=drivesdk">Testcase file</a></td>
<td style="vertical-align:middle">試験事例ファイル (Testcase File) đính kèm trên ticket Redmine</td>
<td style="white-space:nowrap; vertical-align:middle">2026-09-18</td>
</tr>
</tbody>
</table>
