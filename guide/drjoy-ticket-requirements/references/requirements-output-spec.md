# Dr.JOY Attendance — Requirements Output Format Specification

> **Đối tượng đọc:** Dev / Tester xây dựng skill/tool downstream (code investigation, sinh test case) đọc tự động file `requirements.md` do skill BA `drjoy-ticket-requirements` sinh ra.
> **Đây là hợp đồng cấu trúc (structural contract)** — nội dung câu chữ đổi theo từng ticket, nhưng khung (bảng, cột, nhãn, thứ tự) luôn cố định như mô tả dưới đây. Khung này **giống nhau ở mọi độ lớn ticket** (Profile S/M/L — xem §1.1 về file phụ khi ticket lớn). Có **2 trường hợp Description cố tình không đầy đủ** (ngoại lệ nội dung, không phải ngoại lệ cấu trúc) — **bắt buộc đọc §7 (ticket payroll) và §8 (màn hình hoàn toàn mới)** trước khi build tooling suy test case/code investigation, nếu không sẽ suy ra kết quả thiếu mà không có cảnh báo.
> Đồng bộ thủ công với `requirements-template.md` + `req-structure.md` (tài liệu nội bộ BA) — khi 2 file đó đổi cấu trúc bảng/nhãn, file này phải cập nhật theo cùng lượt.

---

## 1. Vị trí file & vòng đời

- Path: `docs/tickets/{redmine_id}/requirements.md`
- Một ticket Dev = một file duy nhất, không đánh version riêng.
- File tồn tại ở **2 trạng thái theo thời gian** — quan trọng khi build tooling downstream:

| Trạng thái | Khi nào | Tín hiệu trong file | Ý nghĩa cho Dev/Test |
| ---------- | ------- | ------------------- | --------------------- |
| **Draft (Mode A)** | Đang chờ Q&A với khách JP | Còn chuỗi `chờ chốt Q&A #` trong Description, hoặc Status `In Progress` với Notes kiểu "Chờ Q…" | Phần chờ Q&A **chưa nên** bắt đầu code/viết test case cứng |
| **Handoff (sau Mode B)** | Q&A đã Resolved/Done | Không còn `chờ chốt Q&A #`; Status `Approved` khi đủ triển khai | Description là bản đầy đủ cuối cùng — an toàn để bắt đầu |

**Tín hiệu máy đọc được:** chuỗi `chờ chốt Q&A #` trong ô Description, và/hoặc Status + Notes. (**Không** dùng heading `## BA-ONLY` — skill **không** gen khối đó từ 2026-08-21.)

> Ticket cũ có thể còn sót `## BA-ONLY` — tooling nên **bỏ qua** section đó; nguồn sự thật vẫn là bảng `## 1. Requirements` + `## 2. Reference Documents`.

Chỉ áp dụng cho **tracker Dev, ticket thường** (không phải payroll — xem §7). Bug ticket dùng format khác hoàn toàn (ghi thẳng lên Sheet `1.VN_Report`, không có file `.md` tương ứng) — đừng áp schema này cho Bug.

### 1.1 Ticket lớn (Profile M/L) có thể sinh thêm file phụ — đừng chỉ đọc `requirements.md`

Ticket được phân loại theo độ lớn **Profile S / M / L** (1 màn hình đơn giản → nhiều màn hình/logic phức tạp). Cấu trúc bảng REQ **giống hệt nhau** ở mọi Profile — không có gì đổi trong schema §2–§4. Nhưng khi ô Description không đủ chỗ chứa hết chi tiết (thường xảy ra ở Profile M/L), sẽ có thêm **file phụ cùng thư mục ticket**:

```text
docs/tickets/{redmine_id}/
  requirements.md   ← luôn có, bảng REQ chính theo schema file này
  1a-….md           ← chỉ có ở một số ticket M/L, khi 1 REQ cần mô tả dài/phức tạp hơn ô Description chứa nổi
  1b-….md           ← tương tự, nếu cần thêm nữa
```

**Với tooling downstream:** nếu chỉ đọc `requirements.md` mà bỏ qua các file `1a-*.md`/`1b-*.md` cùng thư mục, có thể **thiếu thông tin** với ticket lớn mà không có cảnh báo nào báo hiệu đang thiếu — file `requirements.md` vẫn hợp lệ về mặt cấu trúc dù thiếu phần mở rộng. Luôn liệt kê toàn bộ file `docs/tickets/{redmine_id}/*.md` trước khi kết luận đã đọc đủ.

---

## 2. Section `## 1. Requirements` — schema bảng chính

Một bảng HTML duy nhất ngay sau heading. Mỗi REQ = một `<tr>`. Cột cố định theo đúng thứ tự:

| # | Cột (header JP) | Kiểu | Enum / Rule |
| - | ---------------- | ---- | ----------- |
| 1 | ID | số nguyên | Đánh lại liên tục 1, 2, 3… sau khi sort theo Priority |
| 2 | 内容/Description | HTML block — xem §3 | — |
| 3 | 優先度 (Priority) | enum | `High` \| `Normal` \| `Low` |
| 4 | Status | enum | `In Progress` \| `Approved` \| `Rejected` \| `Deferred` — **không bao giờ** `Draft` |
| 5 | 備考 (Notes) | text ngắn | Tóm tắt lý do Status hiện tại (vd. "Chờ Q1, Q2") — không chứa trace Q&A chi tiết |
| 6 | 記入日 (Date) | `yyyy-mm-dd` | Ngày ghi/sửa hàng này |

**Trên Google Sheet Investigation tab `1.REQ` (không phải trong `.md`):** mỗi lượt Q&A khiến REQ đổi, sẽ chèn thêm **một cột mới** `Update yyyy/mm/dd` (theo ngày lượt đó) bên phải cột liền trước — **có thể có nhiều cột Update tích lũy theo thời gian** (`Update 2026/08/07`, `Update 2026/08/12`, …), không phải chỉ một cột duy nhất. Mỗi cột là lịch sử của **riêng lượt đó**: gạch bỏ = nội dung cũ, màu xanh = nội dung mới, `Giữ nguyên` = REQ không đổi ở lượt đó; cột cũ không bị ghi đè khi có cột mới. Các cột này **không tồn tại trong `.md` master** — `.md` luôn giữ bản Description đầy đủ mới nhất, không phải bản delta.

---

## 3. Cấu trúc bên trong ô Description (cột 2) — phần quan trọng nhất để suy ra test case / code investigation

Một ô Description luôn có 3 khối theo thứ tự cố định:

```html
<strong>{Mã màn hình} {Tên chức năng JP} ({tên VN})</strong><br><br>
<strong>Hiện tại:</strong><br>
• bullet mô tả trạng thái HIỆN TẠI của hệ thống (baseline)<br>
…<br><br>
<strong>Update:</strong><br>
• bullet mô tả THAY ĐỔI cần làm (delta)<br>
…
```

### Bảng tín hiệu máy đọc được

| Tín hiệu | Ý nghĩa |
| -------- | ------- |
| Dòng `<strong>` đầu tiên | Mã màn hình, regex `AT\d{4}` — map trực tiếp sang thư mục code theo màn đó (vd. `AT0073` → `web-drjoy/src/app/pages/at/at0073/`) |
| Khối sau `<strong>Hiện tại:</strong>` tới trước `<strong>Update:</strong>` | Baseline — dùng để hiểu ngữ cảnh, **không** phải nguồn test case mới |
| Khối sau `<strong>Update:</strong>` tới hết ô | **Danh sách delta = nguồn test case chính.** Mỗi bullet cấp 1 (`•`) là một điểm Dev cần sửa / Tester cần viết case |
| `&nbsp;&nbsp;•` (bullet cấp 2, thụt vào) | Option/giá trị con của bullet cấp 1 phía trên — thường map 1-1 sang một giá trị test data (vd. mỗi option của radio → ít nhất 1 test case) |
| `<code>...</code>` | Tên field/label/hằng số **nguyên văn** lấy từ UI hoặc code — dùng để grep trực tiếp trong codebase, thường trùng key i18n hoặc tên biến |
| Chuỗi `chờ chốt Q&A #N` trong bullet | Bullet **chưa chốt** — không viết case cứng cho phần này tới khi nội dung đổi (không còn cụm này) ở lượt cập nhật sau |
| `(Tham khảo — đã Release, ticket này không sửa)` | Bullet **không** thuộc phạm vi ticket hiện tại — chỉ để so sánh, đừng suy ra test case từ bullet này |
| Bullet cuối cùng cố định: `Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện.` | Luôn xuất hiện cuối mọi REQ — xác nhận scope áp dụng toàn hệ thống |

**Không có cấu trúc máy đọc kiểu JSON/YAML nhúng.** Nội dung là tiếng Việt tự nhiên có cấu trúc bullet, không phải data thuần. Nếu cần trích xuất chính xác hơn (structured), trao đổi thêm với BA để bổ sung định dạng đánh dấu — hiện chưa có.

---

## 4. Section `## 2. Reference Documents` — schema

Bảng HTML thứ hai, 4 cột: `# | URL | 備考/Notes | 記入日`. Chứa link Figma/slide/spec đính kèm — không map trực tiếp sang test case nhưng là input bổ sung hữu ích cho investigation.

---

## 5. Ví dụ minh họa cấu trúc (nội dung hư cấu — không phải ticket thật)

> **Cố tình dùng dữ liệu giả** (`AT00xx`, `AT00yy`, tính năng "lọc theo trạng thái xử lý") thay vì ticket thật.
> Mục đích file này là dạy **cấu trúc**, không phải dạy nghiệp vụ Attendance cụ thể — ticket thật còn đang review sẽ tiếp tục đổi nội dung, dùng nó làm ví dụ cố định sẽ khiến file này phải sửa theo mỗi lần ticket đổi. Ví dụ dưới **không bao giờ cần cập nhật** trừ khi chính cấu trúc bảng/nhãn thay đổi.

```html
## 1. Requirements

<table style="width:100%; table-layout:fixed; border-collapse:collapse">
<colgroup>
<col style="width:4%" /><col style="width:58%" /><col style="width:8%" />
<col style="width:10%" /><col style="width:12%" /><col style="width:8%" />
</colgroup>
<thead>
<tr>
<th width="4%">ID</th><th width="58%">内容/Description</th><th width="8%">優先度</th>
<th width="10%">Status</th><th width="12%">備考</th><th width="8%">記入日</th>
</tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td><strong>AT00xx 一覧画面 (màn hình danh sách)</strong><br><br>
<strong>Hiện tại:</strong><br>
• MH chưa có option lọc theo <code>処理状態</code> (trạng thái xử lý)<br>
• Danh sách hiển thị toàn bộ bản ghi, không phân biệt trạng thái<br>
• (Tham khảo — đã Release, ticket này không sửa) MH AT00zz đã có option lọc tương tự từ ticket khác<br><br>
<strong>Update:</strong><br>
• Thêm dropdown lọc theo <code>処理状態</code> — vị trí bên trên bảng danh sách<br>
• 3 Option:<br>
&nbsp;&nbsp;• <code>すべて</code> — mặc định. Hiển thị toàn bộ bản ghi như hiện tại<br>
&nbsp;&nbsp;• <code>処理済み</code> — Chỉ hiển thị bản ghi đã xử lý<br>
&nbsp;&nbsp;• <code>未処理</code> — Chỉ hiển thị bản ghi chưa xử lý<br>
• Giữ hay reset giá trị filter khi mở lại MH: chờ chốt Q&amp;A #1<br>
• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện.</td>
<td>High</td><td>In Progress</td><td>Chờ Q1</td><td>2026-08-07</td>
</tr>
<tr>
<td>2</td>
<td><strong>AT00yy ダウンロード (download)</strong><br><br>
<strong>Hiện tại:</strong><br>
• File tải từ AT00xx hiện tại chứa toàn bộ bản ghi, không phân biệt trạng thái<br><br>
<strong>Update:</strong><br>
• File tải phải phản ánh đúng bộ lọc <code>処理状態</code> đang chọn trên AT00xx<br>
• Không cần sửa xử lý phía màn hình — MH đã đọc dữ liệu theo filter hiện tại.<br>
• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện.</td>
<td>High</td><td>In Progress</td><td>Không cần sửa code — xác nhận hành vi</td><td>2026-08-07</td>
</tr>
</tbody>
</table>
```

**Đọc ra được gì từ ví dụ này mà không cần hiểu tiếng Việt sâu:**

| Điều rút ra | Từ tín hiệu nào |
| ----------- | --------------- |
| Cần điều tra code ở `AT00xx` và `AT00yy` | Regex `AT\d{4}` ở đầu mỗi ô |
| REQ 1 còn 1 điểm chưa chốt, chưa nên viết case cứng cho phần đó | `chờ chốt Q&A #1` |
| REQ 2 không cần sửa code, chỉ cần Test xác nhận | Câu literal "Không cần sửa xử lý phía màn hình" + cột Notes "Không cần sửa code" |
| REQ 1 có ít nhất 3 test case theo option | 3 bullet cấp 2 dưới "3 Option:" |
| Đừng viết test case cho AT00zz | Đánh dấu "(Tham khảo — đã Release, ticket này không sửa)" |
| Field cần grep trong code: `処理状態`, `すべて`, `処理済み`, `未処理` | Mọi cụm bọc `<code>` |

---

## 6. Giới hạn — điều Dev/Test không nên giả định khi build tooling

- Số REQ mỗi ticket **không cố định** (1 tới nhiều chục tùy độ lớn ticket) — không hardcode.
- Số bullet trong `Update:` **không cố định** — không hardcode.
- Không phải ticket nào cũng có `## 2. Reference Documents` khác rỗng.
- **Câu hỏi Q&A chi tiết (tiếng Nhật, trạng thái Resolved/Done) không nằm trong `requirements.md`** — nằm ở Sheet Investigation, tab **`2b`** hoặc **`2.Q&A`** tùy template Sheet của từng ticket (một số Investigation Sheet tách riêng `2a`+`2b`, số khác gộp chung một tab `2.Q&A` — tên tab **không cố định**, phải đọc danh sách sheet để biết chính xác), hoặc file nội bộ `qa-proposed.md` (không handoff ra ngoài). Muốn biết "còn gì đang treo", chỉ cần tìm cụm `chờ chốt Q&A #N` ngay trong Description — không cần đọc file khác.
- File này là **snapshot tại thời điểm đọc** — nếu ticket đang Draft (còn `chờ chốt Q&A #` / Status In Progress chờ Q), nội dung Update có thể còn đổi sau khi Q&A chốt. Tooling downstream nên kiểm tra lại định kỳ, không cache vĩnh viễn.

---

## 7. Ticket tính lương (payroll / 給与連携) — có 2 hướng, KHÔNG xử lý giống nhau

Ticket payroll luôn ra file `requirements.md` đúng khung bảng như §2 (ID/Description/Priority/Status/Notes/Date) — cấu trúc không đổi. Nhưng **mức độ đầy đủ của nội dung Description khác nhau tùy hướng ticket** — đây là điểm bắt buộc phải phân biệt trước khi build tooling, nếu gộp chung sẽ suy luận sai cho một trong hai loại.

### Hướng 1 — Ticket phát triển tính lương **mới hoàn toàn**

| | |
| - | - |
| **Nhận diện** | Tiêu đề ticket Redmine chứa cụm **`給与連携開発`** (theo BA: ~99% các ticket có cụm này là Hướng 1, không tuyệt đối 100%) |
| **Nội dung Description** | **Chỉ tổng quan** (tên bệnh viện, mã bệnh viện `officeId`, template liên quan…) — chi tiết từng cột tính lương **không** được dịch/liệt kê vào đây |
| **Chi tiết thật nằm ở đâu** | File/sheet **spec tính lương chi tiết** do BA đính kèm riêng (bảng cột lương, quy tắc tính từng mục) — REQ chỉ có **link** tới đó (Section `## 2. Reference Documents`) |
| **Đủ để suy ra test case trực tiếp từ Description không** | **Không** — muốn có đầy đủ ngữ cảnh phải mở link ở Reference Documents; `requirements.md` chỉ là điểm vào, không phải nguồn đầy đủ |

### Hướng 2 — Ticket sửa đổi / update spec tính lương (đã có Hướng 1 từ trước)

| | |
| - | - |
| **Nhận diện** | Tiêu đề có cụm như `給与連携開発修正`, `給与連携_修正`, `給与連携改修`, `給与連携開発_追加`, hoặc cụm cùng ý nghĩa（sửa/bổ sung/改修 gắn với 給与連携）— **danh sách này không đảm bảo đầy đủ 100%**, còn cụm gần tương tự khác. Thường **relates / là con** của một ticket Hướng 1 — kiểm tra quan hệ ticket trên Redmine để củng cố thêm |
| **Nội dung Description** | **Đầy đủ, cụ thể theo từng mục** — giống hệt mức độ chi tiết của ticket Dev thường (§2–§5), **không** phải overview-only |
| **File spec tính lương chi tiết** | Có thể vẫn được update kèm và đính vào ticket, nhưng đó **không thay thế** việc `requirements.md` phải ghi đủ thông tin |
| **Đủ để suy ra test case trực tiếp từ Description không** | **Có** — không cần mở file đính kèm mới hiểu được scope, giống ticket thường |

**Cảnh báo quan trọng cho tooling:** nếu tool tự động coi **mọi** ticket payroll đều "không đủ chi tiết, phải mở file đính kèm" (đúng cho Hướng 1) rồi áp luôn cho Hướng 2, sẽ **bỏ qua thông tin đã có sẵn ngay trong `requirements.md`** của Hướng 2 một cách không cần thiết. Ngược lại, nếu coi mọi ticket payroll đều "đủ chi tiết trong Description" (đúng cho Hướng 2) rồi áp cho Hướng 1, sẽ suy ra test case/code investigation **thiếu** vì phần cốt lõi nằm ngoài `.md`.

**Khi tiêu đề không khớp rõ danh sách nào ở trên:** BA sẽ tự xác nhận trực tiếp Hướng 1 hay 2 khi giao ticket, hoặc BA dừng lại hỏi trước khi viết REQ — quy tắc nội bộ BA không tự đoán khi tiêu đề mơ hồ. Nghĩa là: tooling downstream **không nên tự suy luận thêm** ngoài 2 bảng trên khi gặp trường hợp biên — nếu gặp REQ payroll không khớp rõ Hướng 1 hay 2, nên coi là **cần xác nhận thủ công**, không đoán.

---

## 8. Ticket tạo màn hình hoàn toàn mới — Description ngắn, chi tiết nằm ở `docs/specs/`

Khi ticket đụng một màn hình **chưa từng có spec** (`docs/specs/at00xx.md` chưa tồn tại), REQ cho màn đó viết theo mẫu rút gọn — khác hẳn REQ thông thường ở §3, và tương tự về bản chất với ticket payroll Hướng 1 ở §7 (Description ngắn + link ra nơi khác), nhưng lý do khác (màn hình mới, không phải payroll):

| | REQ thông thường (§3) | REQ cho màn hình mới |
| - | ---------------------- | --------------------- |
| Khối `Hiện tại:` | Mô tả đầy đủ hành vi hệ thống đang chạy | Chỉ ghi cố định đúng cụm: **"màn hình mới, chưa có"** |
| Khối `Update:` | Đầy đủ bullet mô tả thay đổi | **2–5 bullet tóm tắt phạm vi** + một link Markdown trỏ sang spec mới tạo |
| Nơi có chi tiết thật (field, logic, MSG, mockup) | Ngay trong Description | File **`docs/specs/at00xx.md`** cùng repo — REQ chỉ là điểm vào, không tự chứa |

**Tín hiệu nhận diện:** cụm cố định `màn hình mới, chưa có` trong khối `Hiện tại:`, HOẶC một link dạng `[Spec AT00xx](../../specs/at00xx.md)` (đường dẫn tương đối trỏ vào thư mục `docs/specs/`) trong khối `Update:`.

**Với tooling downstream:** cùng loại rủi ro như §7 — nếu tool coi 2–5 bullet tóm tắt này là "đủ chi tiết" và suy test case/code investigation chỉ từ đó, sẽ **thiếu** toàn bộ field/logic/MSG/mockup thật nằm trong file spec được link tới. Phải đọc kèm file spec, không dừng ở `requirements.md`.
