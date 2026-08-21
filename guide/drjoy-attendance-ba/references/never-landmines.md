# NEVER / landmine đầy đủ (Attendance GenSpec)

> **SKILL.md** chỉ giữ bảng NEVER **nóng** (hay lỗi gần nhất). Tra đủ tại đây khi GenSpec / review.

| NEVER | WHY / Đúng là |
| ----- | ------------- |
| Tách nhiều bảng 1.2.3 theo vùng A/B/C/D | Một bảng HTML; nhóm `colspan="7"` |
| Bullet `-`/`+` trong Description | `•` và `&nbsp;&nbsp;•` |
| Paraphrase MSG JP | Giữ nguyên văn `ja.json` / UI |
| Phụ lục kỹ thuật / Đối tượng đọc / THEO DÕI TÌNH TRẠNG | Spec vận hành |
| Sync Google Docs từ skill này | Deliverable = Markdown |
| Node “Điểm vào” / mã MH shell thừa | Reject review AT0024/26 |
| AT0046 cho quyền jobtype request | AT0026 **利用制限** |
| 1.2.4 chỉ vài MSG “điển hình” | Đủ 100% |
| Load hết `references/` mỗi lần | Progressive disclosure |
| Control chỉ chuyển MH trong bảng 1.2.3 | Thuộc **1.1** |
| Popup hiệu lực quỹ ở “phần chung” mọi type | Chỉ đúng option nghỉ / phụ cấp |
| 未指定 luôn default category | Chỉ khi **đứng đầu** danh sách AT0026 |
| “khoảng ngày” / “chọn cách nhập ngày” | **dải ngày** / **chọn loại request** |
| “thỏa”; “nút”; “staff”; “account khóa”; “mất hiệu lực”; “Chỉ đọc” | thỏa mãn / button / user / account lock / hết hiệu lực / Chỉ xem, không thể edit |
| `As-is` / `as-is` trong prose spec | **Theo hiện trạng** |
| `Menu quản trị` | **menu của Admin** |
| `khi Admin FP12 All` | **khi Admin có quyền FP12 All** |
| `1.2.2 Hình ảnh minh họa` | **`#### 1.2.2 Mockup`** |
| Khai báo abbr `Admin` / `User` generic | Bỏ khỏi Khái niệm viết tắt |
| `nhãn` (VN) | **textlabel** |
| `component` / `page-head` / jargon FE | Bỏ |
| `Nhóm control` (Type) | Liệt kê Type thật cách `/` (vd `ComboBox / Textbox / Table`) |
| `tỷ lệ chuyên cần` | **tỷ lệ đi làm** |
| `Người xem xét` | **Người phê duyệt** (giá trị trống) |
| Validate chỉ “Không” / “Không bắt buộc” / **`Validate: N/A`** / khối Validate trống | Không Validate thật → **bỏ hẳn** khối Validate — **cấm** ghi `N/A` cho đủ form |
| Meta-câu dẫn MSG; “MSG lỗi chung” không JP/link | Chỉ luồng + bảng; JP+(VN) hoặc link |
| “Sau thao tác chính”; “thành công thì toast”; “phần còn lại tải file lỗi” | **Các thao tác chính**; **hiển thị toast message / error popup**; **hiển thị đầy đủ khi tải file lỗi** |
| “biến thể AT00xx” | Ghi **mã MH** + JP+(VN) |
| Đường dẫn 1.1 kèm back / quay MH / giữ search | Đường dẫn chỉ tới MH đang mô tả |
| “nạp user”; “Phần tử đầu”; “đã chỉnh” / “lúc mở” | Hiển thị user / Lý do đầu / đã·đang edit / khi mới vào MH |
| Dòng trống thừa giữa tiêu đề 1.2.4 và “Luồng” | Tiêu đề → anchor → Luồng liền |
| Validate liệt kê M.1…M.n khi MSG dài | Ngắn → JP+(VN); dài → **chỉ link 1.2.4** |
| `1.2.3 Chi tiết từng phần`; prose trước/ngoài bảng | **`#### 1.2.3 Mô tả chi tiết`**; mọi item (kể cả マニュアル) trong **một** bảng HTML |
| Bảng HTML thiếu `border="1"` / `<colgroup>` | Preview hiện như văn bản — thêm border + colgroup (I3ag4) |
| **Dòng trống trong `<table>`** (kể cả trước `Option:`) | Preview **cắt bảng** — xóa mọi dòng trống trong khối HTML (I3ag6) |
| Nhầm bullet trong cột Description là «prose sai» | Bullet **trong `<td>`** là đúng — chỉ cấm text **ngoài** `<table>` |
| `1.2.1` / `§2` bullet `•` prose | **HTML table** — 1.2.1: `#` / `Hạng mục` / `Mô tả`; §2: `MH / setting` / `Quan hệ` |
| `BY_REQUEST` / enum code trong spec | **承認制にする (Chế độ cần approve)** + setting AT0027 — xem terminology «Mã code → cách ghi spec» |
| `Khả năng trên MH` | **Quyền trên MH** |
| Cột `Hành vi tiếp` | **Trạng thái tiếp theo** |
| Default `Rỗng`; “dòng”; “kỳ”; “hai ô ngày”; “Chuyển sang giờ”; “giờ nghỉ giữa ca”; “ngữ cảnh” | blank / bản ghi / loại ngày / dải ngày / convert sang giờ / breaktime / MH |
| “Không hoàn tất thao tác”; giữ/rời “ngữ cảnh” | **Giữ nguyên MH; không cập nhật dữ liệu**; **Giữ / rời MH tùy loại lỗi** |
| Tạo 1.2.4 khi MSG/popup **≤ ~10** (vài toast/confirm/empty) | Gộp JP+(VN) đủ vào item 1.2.3; mục MSG **chỉ** khi số MSG **> ~10** (hoặc nhiều option × hàng chục MSG) |
| Từ **trần** (trần năm / trần giờ / vượt trần…) trong prose VN | **Số … tối đa** / **tối thiểu** (terminology) |
| Nhảy số mục (bỏ MSG vẫn để 1.2.5 rồi 1.2.6) | **Đánh số liên tục** |
| Hai mã MH cùng UI không chia nhánh | Mermaid + bảng nguồn vào / quyền |
| 休暇状況 = “Tình trạng quỹ nghỉ”; AT0026 = “当直｜休暇” | **Tình trạng nghỉ**; **AT0026 申請種類** (+ Option nếu cần) |
| Nhắc phần AT0026 / MH khác không liên quan | Chỉ phần dùng cho MH đang viết |
| §3 nhồi câu hỏi đã trả lời trong bảng | Chỉ câu hỏi nghiệp vụ còn mở |
| Option viết `A / B / C` ngang | Mỗi option một bullet `&nbsp;&nbsp;•` |
| 該当日 = “Ngày tương ứng”; 扱い = “Phân loại có lương…”; 残数参照元 chỉ “Nguồn trừ quỹ” | Target date / Paid type / Nguồn trừ quỹ / Dayoff type |
