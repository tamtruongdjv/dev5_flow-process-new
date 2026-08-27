# Requirements — Redmine #272614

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
<td width="58%" style="width:58%; vertical-align:middle"><strong>AT0073 帳票作成 (tạo report)</strong><br><br><strong>Hiện tại:</strong><br>• MH chưa có option <code>出力単位</code> (đơn vị export) khi chọn loại report 休暇簿 (Dayoff Report)<br>• Export nhiều user, mỗi user 1 file Excel, gộp chung 1 ZIP nếu chọn nhiều user:<br>&nbsp;&nbsp;• (a) User không có lịch sử 所属 (phòng ban) / 雇用形態 (workform) và không thuộc nhiều 休暇グループ (group nghỉ): file Excel của user đó chỉ có 1 sheet<br>&nbsp;&nbsp;• (b) User có lịch sử 所属 (phòng ban) / 雇用形態 (workform) hoặc thuộc nhiều 休暇グループ (group nghỉ): tách thành nhiều sheet trong cùng 1 file<br>&nbsp;&nbsp;&nbsp;&nbsp;• Mỗi sheet ứng với 1 lịch sử/group theo khoảng thời gian tương ứng<br>&nbsp;&nbsp;&nbsp;&nbsp;• Tên sheet = [Tên group nghỉ_yyyymmdd～yyyymmdd]<br>&nbsp;&nbsp;&nbsp;&nbsp;• Rút gọn còn 18 ký tự + dấu ba chấm nếu tên group quá dài<br>&nbsp;&nbsp;&nbsp;&nbsp;• Bỏ ngày kết thúc nếu cần (Excel giới hạn tên sheet 31 ký tự)<br>• (Tham khảo — đã release, ticket này không sửa) 勤務管理簿 (Work Report) đã có <code>出力単位</code> với 2 option tương tự từ #262274<br>&nbsp;&nbsp;• Tên file = [Năm hệ thống hiện tại_tên bệnh viện_tên loại report_thời điểm tạo]<br><br><strong>Update:</strong><br>• Hiển thị <code>出力単位</code> khi chọn loại report 休暇簿 — vị trí, style, text mô tả tương tự Work Report（Excel）đã release<br>• 2 option:<br>&nbsp;&nbsp;• <code>ユーザーごとに1ファイル</code>: mặc định, export mỗi user 1 file Excel, gộp ZIP như hiện tại<br>&nbsp;&nbsp;• <code>1ファイルにまとめる</code>: export 1 file Excel duy nhất, mỗi sheet là 1 user<br>&nbsp;&nbsp;&nbsp;&nbsp;• Tên file = [Năm_tên bệnh viện_休暇簿_thời điểm tạo] — tương tự format hiện tại khi export mỗi user 1 file<br>&nbsp;&nbsp;&nbsp;&nbsp;• Tên sheet = [Employee code_họ tên (kanji)] — tương tự Work Report（Excel）đã release (1 sheet = 1 user)<br>&nbsp;&nbsp;&nbsp;&nbsp;• Nếu 1 user tách thêm nhiều sheet theo lịch sử/group (phụ thuộc Q&A #2 phương án A): Tên sheet = [Employee code_họ tên_Tên group nghỉ_khoảng thời gian]<br>&nbsp;&nbsp;&nbsp;&nbsp;• Cách chia sheet khi 1 user có nhiều 所属履歴 / 雇用形態履歴 / 休暇グループ: chờ chốt Q&A #2<br>&nbsp;&nbsp;&nbsp;&nbsp;• Nội dung và layout mỗi sheet giữ như file từng user hiện tại, trừ thay đổi từ Q&A #2<br>&nbsp;&nbsp;&nbsp;&nbsp;• Số sheet tối đa theo <code>表示件数</code> (25 / 50 / 100), nhiều nhất 100 sheet/file<br>• Khi đổi 帳票種別 (loại report) rồi quay lại: giữ nguyên <code>出力単位</code> đã chọn (tương tự Work Report（Excel）)<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện, đối ứng cho tất cả các loại report Dayoff đang có trên màn hình:<br>&nbsp;&nbsp;• 休暇簿（Excel）<br>&nbsp;&nbsp;• 休暇簿（成育医療研究センター）（Excel）<br>&nbsp;&nbsp;• 休暇簿（東京大学）（Excel）</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">In Progress</td>
<td width="12%" style="width:12%; vertical-align:middle">Chờ Q2 chia sheet</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-08-07</td>
</tr>
<tr>
<td width="4%" style="width:4%; white-space:nowrap; vertical-align:middle">2</td>
<td width="58%" style="width:58%; vertical-align:middle"><strong>AT0029 データダウンロード (download)</strong><br><br><strong>Hiện tại:</strong><br>• File 休暇簿 tạo từ AT0073 hiện tại option <code>帳票</code> của MH để user download<br>• Export nhiều user theo cách hiện tại: file download về là ZIP chứa nhiều file Excel<br>• MH lấy đúng đuôi file (.zip hay .xlsx) theo file thật đã tạo ra<br>• Tên file khi download = [Năm_tên bệnh viện_tên loại report_thời điểm download]<br>&nbsp;&nbsp;• Giữ nguyên đuôi file thật (.xlsx hoặc .zip tùy option đã chọn lúc tạo)<br>&nbsp;&nbsp;• 3 phần đầu (năm, tên bệnh viện, tên loại report) giữ nguyên từ file đã lưu, chỉ đổi phần thời điểm<br><br><strong>Update:</strong><br>• Chọn <code>ユーザーごとに1ファイル</code> trên AT0073: MH vẫn cho download ZIP như hiện tại<br>• Chọn <code>1ファイルにまとめる</code> trên AT0073: MH cho download 1 file Excel duy nhất cho lần tạo đó<br>• Không đổi filter, danh sách, quyền download hay thao tác nào khác của MH<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện, đối ứng cho tất cả các loại report Dayoff đang có trên màn hình:<br>&nbsp;&nbsp;• 休暇簿（Excel）<br>&nbsp;&nbsp;• 休暇簿（成育医療研究センター）（Excel）<br>&nbsp;&nbsp;• 休暇簿（東京大学）（Excel）</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">High</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">In Progress</td>
<td width="12%" style="width:12%; vertical-align:middle">Không cần sửa code — MH đã tự lấy đúng đuôi file theo file thật. Test xác nhận lại đúng hành vi này ở cả 2 phía (tạo ở AT0073, download ở AT0029)</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">2026-08-07</td>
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
<td style="vertical-align:middle"><a href="https://redmine.famishare.jp/issues/262274">Ticket #262274</a></td>
<td style="vertical-align:middle">Ticket Released cùng option cho 勤務管理簿 bản Excel</td>
<td style="white-space:nowrap; vertical-align:middle">2026-08-07</td>
</tr>
<tr>
<td style="white-space:nowrap; vertical-align:middle">2</td>
<td style="vertical-align:middle"><a href="https://redmine.famishare.jp/attachments/download/76803/AT0073%E3%81%AE%E5%B8%B3%E7%A5%A8%E4%BD%9C%E6%88%90%E3%81%AE%E5%87%BA%E5%8A%9B%E5%8D%98%E4%BD%8D%E3%81%AE%E3%82%A4%E3%83%A1%E3%83%BC%E3%82%B8.html">Ảnh UI 出力単位</a></td>
<td style="vertical-align:middle">Ảnh UI 出力単位 (đính kèm #262274)</td>
<td style="white-space:nowrap; vertical-align:middle">2026-08-07</td>
</tr>
<tr>
<td style="white-space:nowrap; vertical-align:middle">3</td>
<td style="vertical-align:middle"><a href="https://redmine.famishare.jp/issues/218479">Ticket #218479</a></td>
<td style="vertical-align:middle">Ticket Released — chuyển 休暇簿 từ PDF sang Excel; nguồn format tên file/tên sheet + logic chia sheet theo lịch sử/group đang dùng</td>
<td style="white-space:nowrap; vertical-align:middle">2026-08-14</td>
</tr>
</tbody>
</table>
