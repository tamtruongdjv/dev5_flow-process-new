# Thuật ngữ Attendance

> **Bản trong skill REQ** — nội dung **giống** GenSpec (`drjoy-attendance-ba/references/terminology.md`).  
> **Sync thủ công:** sửa từ điển ở GenSpec (master) → copy sang file này (hoặc ngược lại nếu chỉ sửa bên REQ) rồi đẩy **cả hai** skill lên GitHub khi publish.  
> **Khi đọc (skill REQ):** khi viết Description trong `requirements.md` (và ghi chú nội bộ ở `meta.md` / `qa-proposed.md` nếu cần).

> **Khi đọc (GenSpec gốc):** khi viết Điều kiện / Description / MSG, hoặc sau review sửa từ.

### Thuật ngữ Attendance thống nhất (mọi MH liên quan)

> **Bảng dưới = từ đã chốt sau review** (ưu tiên cao nhất khi trùng nghĩa).  
> **Bảng không phải danh sách đóng.** Màn sau gặp từ mới / gần giống → áp dụng **Nguyên tắc chọn từ** bên dưới, rồi **bổ sung vào bảng** sau khi BA xác nhận — để lần sau không dịch lệch lại.

#### Nguyên tắc chọn từ / dịch khi gặp thuật ngữ MỚI hoặc GẦN GIỐNG (bắt buộc)

Khi viết Điều kiện / Description / MSG và **chưa có dòng khớp 100%** trong bảng:

1. **Tìm họ từ đã chốt trước** — ưu tiên tái sử dụng cụm đã có (VD đã có **Request nghỉ**, **Chấm công**, **Ngày nghỉ** → từ mới cùng họ phải cùng “họ” đó, không đặt tên lệch).
2. **Phân tầng JP vs VN**
   - Label / MSG trên UI: giữ **nguyên văn JP** + `(VN ngắn)`.
   - Cột Điều kiện / lời BA: ưu tiên **VN nghiệp vụ thống nhất**; chỉ giữ JP khi là tên setting/menu cần tra đúng.
3. **Ưu tiên từ domain Attendance đã dùng trong Skill** hơn dịch word-by-word từ điển
   - Hành động User gửi đơn → **Request …** (không “đơn”, “xin phép” tùy hứng).
   - 打刻 / xác nhận giờ làm → **Chấm công** (không “giờ lao động”, “đóng dấu”).
   - Ngày loại working có plan → **Ngày working (có plan inside)**; giờ định mức plan → **Giờ plan inside**.
   - 休暇取得日 → **Ngày nghỉ** (cấm “ngày lấy”; “ngày nghỉ bù” chỉ cho **代休**).
   - 休憩 (mô tả VN) → **Break time**; 締め tháng → **Chốt chấm công**.
   - 勤務パターン → **WP** (Work pattern); **không** nhầm với **WF** = Workform (雇用形態).
   - 勤務種類 → **WTT** (Working time type).
4. **Cấm dịch “đẹp nhưng lệch nghiệp vụ”**
   - Không dịch tự do sang từ đời thường nếu đã có thuật ngữ BA (`setting`, `Workform`, `jobtype`, `Disable`, `ON/OFF`).
   - Không dùng thuật ngữ dev (`route`, tên field, API, “ghi DB”).
5. **Cùng một khái niệm = một cách viết trong toàn module**
   - Gặp từ gần giống dòng bảng → **dùng đúng cột “Dùng thống nhất”**, không tạo biến thể (“làm việc ngày nghỉ” vs “đi làm ngày nghỉ”).
6. **Từ hoàn toàn mới (chưa có họ từ)**
   - Đề xuất 1 cụm VN ngắn, dễ hiểu cho User/Admin.
   - Ghi tạm trong spec theo đề xuất đó.
   - **Hỏi BA xác nhận** (hoặc ghi mục 3 nếu chưa chắc).
   - Sau khi chốt → **thêm 1 dòng vào bảng dưới** (+ Grep cấm biến thể sai nếu cần).
7. **Sau mỗi lần BA review sửa từ**
   - Agent **bắt buộc** cập nhật bảng này (và Grep regression nếu có cụm cấm mới) — không chỉ sửa đúng một file spec rồi quên.

**Không** dựa vào “nhớ hội thoại cũ”: chỉ Skill + bảng thuật ngữ (+ rule dự án nếu có) mới được coi là nguồn nhớ bền.

| Không dùng / tránh | Dùng thống nhất |
| ------------------ | --------------- |
| Comment bắt buộc mà trống; Ô giờ bắt buộc trống | … **Bắt buộc nhập nhưng lại để trống** |
| Ngày bắt đầu quá 3 tháng trước | Ngày bắt đầu **Quá ba tháng quá khứ** |
| Request hộ xuyên phòng ban | Request hộ **Phòng ban khác** |
| Tháng đã 締め; Khóa tháng; chỉ nói “締め” mơ hồ | Tháng đã **Chốt chấm công**; thao tác 締め処理 → **Xử lý chốt chấm công** |
| hình thức lao động; 雇用形態 (khi viết VN) | **Workform** (viết tắt **WF** sau khi khai báo) — **khác** 勤務パターン (**WP**) |
| OT / 研鑽 | OT / **Research** (trong Điều kiện / mô tả VN — không để 研鑽 trần) |
| Cùng ngày đã có giờ đi làm / 打刻; giờ lao động | Cùng ngày đã có **Chấm công** |
| Rời trang … chưa gửi | Rời trang … **Chưa lưu** |
| ngày plan inside (nói loại ngày) | **Ngày working (có plan inside)** |
| Trùng nghỉ cùng ngày nửa ngày; Đã nghỉ cùng ngày | Cùng ngày đã có **Request nghỉ** |
| Ngày nghỉ đã 打刻確定 | Ngày nghỉ đã **Chấm công** |
| Cùng ngày đã 休日出勤 | Cùng ngày đã có **Request đi làm ngày nghỉ** |
| Nghỉ giải lao; 休憩 (khi viết VN mô tả) | **Break time** (JP UI 休憩時間 giữ nguyên + `(Break time)`) |
| ngày lấy; ngày nghỉ bù (休暇取得日) | **Ngày nghỉ** (cấm “ngày lấy” / “ngày nghỉ bù” cho 休暇取得日) |
| 振替休日 / 代休 (loại nghỉ) | **Nghỉ thay thế** / **Nghỉ bù** |
| Dính 同日申請制限対象 | Cùng ngày đã có request với phụ cấp được setting ở **同日申請制限対象** (**Đối tượng hạn chế request cùng ngày**) |
| Ngày làm (khi đối chiếu 勤務日 / loại ngày) | **Ngày working** (cùng họ **Ngày working (có plan inside)**); khi nói hành động đi làm ngày nghỉ → vẫn dùng **Ngày đi làm** / **Request đi làm ngày nghỉ** |
| Khung giờ qua ngày; 日跨ぎ | Khung giờ **Bị xuyên ngày** / **Xuyên ngày** |
| 月跨ぎ | **Xuyên tháng** |
| Lý do nghỉ … trong kỳ; khoảng ngày (khi chọn 期間で指定) | … trong **Dải ngày đang chọn**; mode **期間で指定** = **Request dải ngày**; **日付で指定** = **Request đơn ngày** |
| 所定時間 (khi nói plan); 勤務予定 (khi nói dữ liệu plan) | **Giờ plan inside** / **Plan** (UI 勤務予定 giữ JP + `(Plan)` khi cần) |
| 未指定 所定時間 | **Chưa chỉ định giờ plan inside** |
| 時間休 không giao 所定時間 | Giờ request nghỉ theo giờ **Không trùng với giờ plan inside** |
| Xin nghỉ ngày nghỉ — chỉ 終日休 | Ngày nghỉ chỉ được **Request nghỉ cả ngày** |
| Quỹ nghỉ “không đủ” (hai case); 残数 / 残日数 “còn lại” mơ hồ | (1) **Quỹ còn lại** trên MH không đủ tiêu thụ các ngày đang chọn; (2) Quỹ còn lại trên MH **nhìn có vẻ đủ** nhưng tổng request đang gửi + **request new** khác vượt quỹ nên không tiêu thụ được — **chốt lại BA 2026-08-15: chỉ dùng «Quỹ còn lại», bỏ «Số dư»** (đảo ngược chốt cũ dùng cả hai cách gọi) |
| 申請中 (status) | **request new** — **chốt lại BA 2026-08-15**, đảo ngược chốt cũ dùng **New** đơn lẻ |
| 承認済 | **request approve** — **chốt lại BA 2026-08-15**, đảo ngược chốt cũ dùng **Đã approved** |
| 有効期限 / 有効期間 (quỹ nghỉ) “hạn sử dụng” | **Hiệu lực** / **Khoảng hiệu lực** (không “hạn sử dụng”) |
| Quản trị viên / Admin xanh / gọi tắt mơ hồ quyền | Theo đúng mã quyền (xem khối Admin dưới) |

#### Bổ sung — từ hay gặp Attendance (đã đối chiếu; trùng/gần nghĩa đã gộp vào bảng trên)

| Không dùng / tránh | Dùng thống nhất |
| ------------------ | --------------- |
| 区分 (day type) dịch lung tung | **Daytype** (UI 区分 giữ JP + `(Daytype)`) |
| 対象日; ngày đối tượng (lẫn với tháng setting) | **Target date** (UI 対象日); 申請対象日時 → **Ngày giờ target date** |
| Duyệt nhiều / approve all | **Approve hàng loạt** (一括承認) |
| 休暇付与 / grant leave (đủ cụm 休暇付与) | **Cấp quỹ nghỉ** |
| 付与 đứng một mình（nhãn dòng / không kèm 休暇） | **付与（cấp phép）** hoặc **付与（cấp quỹ）** — không bắt buộc viết đủ “cấp quỹ nghỉ” |
| 有休自動付与 | **Cấp quỹ tự động** |
| As-is / as-is (trong prose spec) | **Theo hiện trạng** |
| Menu quản trị | **menu của Admin** |
| khi Admin FP12 All (thiếu “quyền”) | **khi Admin có quyền FP12 All** |
| Khoảng cách cấp quỹ; chu kỳ (付与の間隔) | **Tần suất cấp phép** / **tần suất** |
| ngày thực thi cấp; thực thi (付与実行…) | **ngày thực hiện cấp** / **thực hiện** |
| nhãn (khi nói text hiển thị cạnh field/option — chốt BA 2026-08-07: tuyệt đối không dùng「nhãn」) | **text label** |
| tỷ lệ chuyên cần (出勤率) | **tỷ lệ đi làm** |
| “ngày working” trần khi nghĩa là ngày có Check-in | **ngày đi làm** — giữ **ngày working (có plan inside)** khi nói Daytype có plan |
| Người xem xét (meta tài liệu) | **Người phê duyệt** — giá trị **để trống** |
| Khai báo abbr generic Admin / User | **Không** đưa vào Khái niệm viết tắt (dùng thẳng trong prose) |
| 1.2.2 Hình ảnh minh họa | **`#### 1.2.2 Mockup`** |
| Đoạn mô tả / note hướng dẫn trên mục default / mục phụ chỉ bảng | **Bỏ** — chỉ để bảng detail |
| Nhảy số mục sau khi bỏ MSG | **Đánh số liên tục** (vd AT0074: 1.2.4 Default, 1.2.5 Pass/Fail) |
| 出勤 / 退勤 (ô giờ vào–ra) gọi chung “chấm công” khi cần tách | **Check-in** / **Check-out** (打刻 tổng quát vẫn → **Chấm công**) |
| 控除 | **Khấu trừ** |
| 勤務しない日 | **Ngày non working** |
| 明け | **Ngày open** |
| 所定休日 | **Ngày office** |
| 法定休日 | **Ngày legal** |
| 勤務パターン; pattern làm việc; nhầm với workform/WF | **Work pattern** (viết tắt **WP** sau khi khai báo) |
| 病院の設定と同じ勤務時間 / giống setting BV (pattern) | **WP Office** |
| 個別に設定した勤務時間; 個別設定 (pattern) | **WP Cá nhân** |
| 変形労働制 (pattern) — tránh chỉ “biến hình” nếu chưa khai báo WP | **WP Chuyển đổi** |
| 裁量労働制 (pattern) — tránh chỉ “discretionary” nếu chưa khai báo WP | **WP Tùy ý** |
| 所属 (khi nói org) / “所属 của user” | **Phòng ban** / **phòng ban của user** |
| 職員コード | **Employee code** |
| 全体管理者 | **Admin FP12 All** |
| 全体承認者 | **Admin FP15 All** |
| 所属管理者 | **Admin FP12 Limited** |
| 所属承認者 | **Admin FP15 Limited** |
| 個別管理者 | **Admin FP18** |
| 個別承認者 | **Admin FP16** |
| 職名 | **Job title** |
| 入職日 | **Ngày vào làm** |
| 役職者 | **Flag chức vụ** |
| 帳票 (chung) | **Report** |
| 「xuất」/「xuất file」/「xuất dữ liệu」(hành động export) | **export** — vd. `export nhiều user`, `出力単位 (đơn vị export)` |
| 「tải dữ liệu」/「tải về」(chốt BA 2026-08-07) | **download** — AT0029 データダウンロード **(download)** |
| 「dữ liệu」 | **data** |
| **Viết hoa giữa câu** | Từ mượn giữa câu viết **thường**: `user`, `data`, `export`, `download`, `option`, `report` — chỉ hoa ở đầu câu / đầu tiêu đề |
| 休暇簿（NEVER: sổ nghỉ / Work Report theo năm） | **Dayoff Report** |
| 勤務管理簿（NEVER: 勤務管理表 nếu UI là 簿） | **Work Report** |
| 年間出勤簿 | **Work Report theo năm** |
| 勤務管理表 / 休暇表（alias cũ — ưu tiên 簿 nếu UI/code dùng 簿） | **Work Report** / **Dayoff Report** |
| ユーザー名 | **Tên user** |
| 休暇履歴 / “Lịch sử quỹ nghỉ” | **Lịch sử nghỉ** |
| 休暇名 (khi nói master lý do nghỉ trên MH quản lý quỹ) / “loại nghỉ” mơ hồ | **Tên lý do nghỉ master** (UI 休暇名 giữ JP + `(tên lý do nghỉ master)`) |
| “biến thể AT00xx” khi gọi MH khác | Ghi **mã MH** + tên JP+(VN) — **không** dùng “biến thể” |
| số bán góc; 半角数字 dịch “bán góc” | **Số nửa độ rộng** |
| inclusive; tính inclusive | **Tính cả ngày bắt đầu và ngày kết thúc** |
| suffix (đơn vị cạnh ô nhập) | **Text đơn vị** |
| trần số ngày / trần giờ | **Số ngày tối đa** / **số giờ tối đa** |
| nạp user (khi mở MH) | **Hiển thị user** |
| Phần tử đầu (dropdown 休暇名) | **Lý do đầu** |
| form đã/đang chỉnh; lúc mở | **đã/đang edit**; **khi mới vào MH** |
| Khả năng trên MH | **Quyền trên MH** |
| 1.2.3 Chi tiết từng phần | **1.2.3 Mô tả chi tiết** (tên cố định) |
| Hành vi tiếp (cột 1.2.4) | **Trạng thái tiếp theo** |
| Ở lại MH | **Giữ nguyên MH** / **giữ nguyên MH** |
| Default “Rỗng” | **blank** |
| “dòng” khi nói record lịch sử / list | **bản ghi** |
| “kỳ” (filter 期間を選択 trên lịch sử quỹ) | **loại ngày** |
| “hai ô ngày” (filter khoảng) | **dải ngày** |
| 該当日 / “Ngày tương ứng” | **Target date** (UI 該当日 + `(Target date)`) |
| 残数参照元 chỉ “Nguồn trừ quỹ” | **Nguồn trừ quỹ / Dayoff type** |
| 扱い / “Phân loại có lương / không lương” | **Paid type** |
| “Chuyển sang giờ” / “chuyển đổi sang giờ” (時間に変換) | **Convert sang giờ** |
| “giờ nghỉ giữa ca” (休憩) | **breaktime** |
| “ngữ cảnh” khi nói ở lại / rời màn | **MH** |
| 休暇状況 / “Tình trạng quỹ nghỉ” | **Tình trạng nghỉ** (UI 休暇状況 + `(Tình trạng nghỉ)`) |
| Gọi AT0026 bằng “当直｜休暇” / tên option ghép | **AT0026 申請種類** (+ Option **休暇** / … nếu cần chỉ option) |
| Nhắc option / phần AT0026 không liên quan MH đang viết | **Bỏ** — chỉ mô tả phần dùng cho MH |
| “Điểm vào” (mục Liên quan) | **Mở MH bằng…** / mô tả quan hệ cụ thể — không dùng “Điểm vào” |
| Bản ghi cấp (grant log) | **Bản ghi cấp quỹ** |
| 失効 (quỹ / 失効日数) “mất hiệu lực” | **Thu hồi** |
| 回収 / 回収処理 / 未回収 / 回収済み（Job047, quỹ nghỉ） | **NEVER** — dùng **失効** / **未失効** / **失効済**; VN: **Thu hồi** / **chưa 失効** / **đã 失効** — không 「hết hiệu lực」 |
| 有効期限切れ（未失効） | Giữ JP; VN: hết khoảng hiệu lực nhưng **chưa 失効**（Job047 chưa chạy） |
| 失効済 | Giữ JP; VN: quỹ **đã 失効** |
| 付与分 | **Quỹ cấp** |
| 基準日 | **Ngày tiêu chuẩn** |
| 本登録 / 仮登録 | **Account chính thức** / **Account tạm** |
| Account khóa / đang khóa (account) | **Account lock** |
| Staff / staff (khi nói người dùng hệ thống) | **User** / **user** |
| Nút (UI control) | **Button** / **button** (giữa câu viết thường; đầu Type: **Button**) |
| “thỏa” đứng một mình (không thỏa / đồng thời thỏa / thỏa điều kiện / thỏa filter) | **Thỏa mãn** — luôn viết đủ **không thỏa mãn** / **đồng thời thỏa mãn** / **thỏa mãn điều kiện** / **thỏa mãn filter** |
| lựa chọn (pulldown / danh sách option UI) | **option** — vd.「Hai option:」「chọn option」 |
| Nghiệp vụ: Chỉ đọc | **Chỉ xem, không thể edit** |
| 実績; 勤務実績 | **Actual** |
| 兼業; 副業 | **Subjob** |
| 勤務種類; loại giờ làm (nhầm WTT) | **Working time type** (viết tắt **WTT** sau khi khai báo) |
| プリセット | **Preset** |
| 休憩自動差し引き | **Trừ giờ nghỉ tự động** |
| 週パターン | **Week pattern** |
| dạng lưới (khi mô tả layout nhiều cột dữ liệu, vd. bảng 3 cột 休暇残数 trên Mobile) — chốt BA 2026-08-26, #269855 | **dạng bảng** |

#### Checklist khi gặp từ mới trên MH đang viết

- [ ] Đã soi bảng + nguyên tắc họ từ ở trên
- [ ] JP UI giữ nguyên + `(VN)`; Điều kiện dùng VN thống nhất
- [ ] Không tạo biến thể của từ đã chốt
- [ ] Nếu từ mới: đề xuất → BA chốt → **thêm vào bảng** trong cùng lần làm việc (khi được yêu cầu cập nhật Skill)

