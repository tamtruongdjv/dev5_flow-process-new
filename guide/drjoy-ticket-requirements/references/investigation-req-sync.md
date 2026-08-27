# Ghi Requirements lên Investigation Sheet tab `1.REQ` (Dev — bắt buộc)

> **Đồng bộ bắt buộc:** Mọi thay đổi `docs/tickets/{id}/requirements.md` → **phải sync** tab **`1.REQ`** trong **cùng lượt** (`sync_req_to_sheet.py`). Master `.md` và Sheet **phải khớp** — không báo xong nếu chỉ sửa một nơi.
>
> **Chốt BA:** Ticket **Dev** — sau khi gen / update `requirements.md`, **đồng bộ bảng REQ** lên tab **`1.REQ`** trên cùng file Investigation（Q&A `2b` / `2.Q&A`）.
> **Master** vẫn là repo `docs/tickets/{id}/requirements.md`; Sheet = view trên Investigation cho team JP/VN.

---

## Phân biệt QUAN TRỌNG — hai khái niệm「Update」

| Khái niệm | Vị trí | Khi nào có | Mục đích |
| -------- | ------ | ---------- | -------- |
| **Nhãn `Update:` trong Description** | Ô **内容/Description**（cột D）— cả `.md` lẫn Sheet | **Luôn** từ Mode A gen mới | Mô tả **thay đổi cần làm** cho Dev/TE（bullet sau `Hiện tại:`） |
| **Cột Sheet `Update yyyy/mm/dd`** | Cột **riêng**（thường E, hoặc E/F/… nếu nhiều lần cập nhật） | **Chỉ sau Mode B** khi Q&A làm đổi REQ đã chốt | Ghi **toàn bộ spec mới nhất** của REQ, phần mới thêm tô xanh（chốt BA 2026-08-19, xem §3） |

**Không nhầm lẫn:** Mode A **không** tạo cột Sheet Update dù Description đã có nhãn **`Update:`**.
Lỗi #272614 xảy ra khi script ghi cột Update trống lần đầu → lệch dropdown Priority/Status.

---

## Vòng đời cột Update trên Sheet（quy tắc BA — bắt buộc）

### 1. Lần đầu chốt REQ（Mode A）

| Rule | Chi tiết |
| ---- | -------- |
| **Không có cột Update** | Header hàng 4: **ID** \| **内容/Description** \| **優先度/Priority** \| **Status** \| **備考/Notes** \| **記入日**（6 cột dữ liệu C～H） |
| Description（cột D） | Sync **toàn bộ** nội dung từ `requirements.md`（có `Hiện tại:` + `Update:` bên trong ô） |
| Script | `sync_req_to_sheet.py` **đọc header hàng 4** — nếu cột E là Priority/優先度 → **không** chèn cột Update trống |

### 2. Sau Q&A — cập nhật REQ đã chốt（Mode B）

Chỉ khi có Q **Resolved / Done** dẫn tới **bổ sung / sửa** nội dung REQ so với bản đã sync trước đó:

| Bước | Hành động |
| ---- | --------- |
| 1 | Cập nhật `requirements.md`（Description đầy đủ phiên bản mới） |
| 2 | **Thêm một cột** header **`Update yyyy/mm/dd`**（ngày chốt Mode B; vd. `Update 2026/08/03`） |
| 3 | Chèn cột **trước** Priority（cột Update mới = E; Priority/Status/Notes/記入日 dịch sang phải） |
| 4 | Lần Mode B tiếp theo（nếu có）→ thêm cột `Update yyyy/mm/dd` **mới**; các cột Update cũ **giữ nguyên** làm lịch sử |

Nếu Mode B **không** đổi nội dung REQ nào → **không** thêm cột Update mới.

### 3. Nội dung ghi trong cột `Update yyyy/mm/dd`（từng hàng REQ）

**Chốt BA 2026-08-20 — model "track changes"（thay bản full-spec-luôn-đen-trừ-phần-thêm 08-19; giữ lại nhãn `Giữ nguyên` từ bản gốc）:**

So sánh REQ **trước Mode B** vs **sau Mode B**（theo từng hàng ID）:

| Trường hợp | Ghi trong ô cột Update |
| ---------- | ---------------------- |
| REQ **không đổi 1 chữ nào** | **`Giữ nguyên`**（chính xác chuỗi này）, chữ đen — tín hiệu cho BA/JP: Description bên trái là bản đúng |
| REQ **có thêm / xoá / sửa** | Viết lại **toàn bộ nội dung cũ làm khung**, rồi đánh dấu: đoạn **xoá** → gạch ngang + xanh (vẫn hiển thị, không ẩn); đoạn **thêm mới** → chèn đúng vị trí, xanh (không gạch); đoạn **sửa** → dòng cũ gạch+xanh ngay trước dòng mới xanh (không gạch), để so sánh trực tiếp; đoạn **không đổi** → chữ đen |

Mục tiêu: nhìn vào cột Update, phần **màu xanh** (dù gạch hay không) chính là toàn bộ delta so với bản trước; phần đen là spec không đổi.

**Ví dụ ô Update khi có REQ bị sửa**（plain text minh hoạ; `~~...~~` = gạch+xanh, `[xanh]...[/xanh]` = xanh không gạch）:

```text
AT0073 Work Report
Update: Thêm pulldown 出力単位 ~~với 2 option.~~
Update: Thêm pulldown 出力単位 [xanh]với 3 option, default「1ファイルにまとめる（ユーザー別シート）」.[/xanh]
```

**Format Google Sheets**（khi sync / ghi tay）:

| Phần | Format |
| ---- | ------ |
| `Giữ nguyên` | Chữ đen mặc định, không gạch |
| Nội dung không đổi (trong REQ có sửa) | Chữ đen mặc định, không gạch |
| Đoạn bị xoá / bị thay | `textFormat.strikethrough = true` **+** `foregroundColor` xanh（RGB 0, 0, 255）— gạch **và** xanh cùng lúc |
| Đoạn thêm mới / thay thế | `foregroundColor` xanh, **không** gạch |

**Không trích dẫn Q# / nguồn Q&A trong ô này** — chỉ ghi nội dung spec thuần, không viết kiểu "(Q16, Resolved)" hay "chốt theo phương án ①"; nội dung phương án phải viết rõ ra chữ, không nhắc số phương án (người đọc REQ không có ngữ cảnh Q&A). Trace về Q&A nào để riêng ở `qa-proposed.md`.

Cột **Description（D）** = bản đầy đủ mới nhất（master `.md`）. Cột **Update** cuối cùng = bản đầy đủ **có đánh dấu track-changes** so với snapshot trước — không phải bản sạch như Description.

### 3.1 Nhiều lần update → nhiều cột

Mỗi lượt Mode B làm đổi REQ = **thêm một cột mới**, không ghi đè cột Update cũ. Lịch sử các lần đổi phải đọc được từ trái sang phải.

| | |
| - | - |
| **Tên cột** | `Update yyyy/mm/dd`（ngày chạy Mode B）. Trùng ngày → thêm hậu tố `Update 2026/08/07 (2)` |
| **Vị trí** | Chèn **bên phải** cột Update gần nhất; cột cũ **giữ nguyên nội dung + format** |
| **Phạm vi so sánh** | Cột Update thứ N so với **cột Update thứ N−1**（không so với bản gốc）— mỗi cột là delta của **một lượt** |
| **Mọi cột Update xử lý giống nhau** | So với cột Update liền trước（hoặc Description gốc nếu là cột đầu tiên）: không đổi → `Giữ nguyên`; có đổi → track-changes đầy đủ (gạch+xanh phần xoá/thay, xanh phần thêm/thay, đen phần giữ nguyên). Cột thứ 3, thứ 4 cũng theo đúng luật này |

### 3.2 Ticket chưa từng update → không có cột Update

Ticket mới gen（Mode A）**chưa** có cột Update. Bảng chỉ có tới cột Description, text thường — **không** gạch bỏ, **không** màu xanh ở bất kỳ đâu.

Cột Update đầu tiên chỉ sinh ra ở **lượt Mode B đầu tiên có REQ thật sự đổi**. Mode B chạy mà không REQ nào đổi → **không** tạo cột mới.

BA tự bôi màu / gạch tay trên Sheet là việc của BA — skill **không** xoá, **không** chuẩn hoá lại các format đó.

### 3.3 Lệnh chạy

```bash
# Mode A / sync thường — KHÔNG tạo cột Update
python scripts/sync_req_to_sheet.py {ticket}

# Mode B — tạo cột Update mới cho lượt hôm nay
# --allow-req BẮT BUỘC: khai báo đúng REQ id đang sửa (lặp lại cho từng id) —
# thiếu hoặc sai id nào, REQ đó đổi mà không khai báo sẽ bị guard chặn (exit 4)
python scripts/sync_req_to_sheet.py {ticket} --update-col 2026/08/07 --allow-req 3
```

Script tự làm được toàn bộ §3 / §3.1 / §3.2:

| Việc | Trạng thái |
| ---- | ---------- |
| Bold cột D（tiêu đề MH + `Hiện tại:` + `Update:`） | ✅ |
| Chèn cột `Update yyyy/mm/dd` mới bên phải, cột cũ **không bị đụng** | ✅ |
| REQ không đổi → ghi `Giữ nguyên` | ✅ |
| REQ đổi → ghi track-changes đầy đủ: đoạn xoá/thay `strikethrough` + `foregroundColor` xanh, đoạn thêm/thay mới xanh không gạch | ✅ |
| Cột Update mới chèn → tự set độ rộng bằng cột Description（tránh bị co lại 100px mặc định） | ✅ |
| Trùng ngày → tự thêm hậu tố `(2)`, `(3)` | ✅ |
| REQ mới xuất hiện → toàn bộ nội dung màu xanh | ✅ |

### 3.4 Mốc so sánh — `.skill-state.json`

Delta tính bằng cách so Description hiện tại với **bản chụp lần sync trước**, lưu ở `docs/tickets/{id}/.skill-state.json`:

```json
{
  "requirements_md_hash": "…",
  "req_snapshot": { "1": "<Description REQ 1 lúc sync trước>", "2": "…" },
  "update_columns": ["Update 2026/08/07"],
  "ba_ack": null
}
```

**Không xoá file này** — mất nó thì lượt Mode B kế tiếp không biết REQ nào đổi, sẽ coi mọi REQ là mới.

### 3.5 BA sửa tay

Trước khi ghi, script so hash `requirements.md` với `requirements_md_hash`. Lệch → **dừng, exit code 2**, in cảnh báo, không ghi gì lên Sheet:

```bash
# BA xác nhận đúng là mình sửa → lấy bản hiện tại làm mốc mới, lần sau không hỏi lại
python scripts/sync_req_to_sheet.py {ticket} --ack-ba-edit --update-col 2026/08/07 --allow-req 3
```

### 3.6 Guard phạm vi Mode B — `--allow-req` (chốt BA 2026-08-20, sự cố #273663 FC-07)

`--update-col` **luôn đòi hỏi** `--allow-req <id>` cho từng REQ thực sự thuộc phạm vi Q&A đang áp dụng. Script tự so Description hiện tại với snapshot lượt trước; REQ nào đổi mà **không** nằm trong `--allow-req` → **dừng, exit 4, không ghi gì lên Sheet** (không có cách bỏ qua guard này). Mục đích: chặn đúng lỗi đã xảy ra — chạy find & replace/đổi thuật ngữ hàng loạt vô tình sửa vào Description của REQ không liên quan Q&A. REQ hoàn toàn mới (chưa có trong snapshot) không bị guard này chặn.

### 3.7 Sheet bị sửa tay ngoài quy trình — `--ack-sheet-edit` (sự cố #273969 FC-08, 2026-08-25)

Đối xứng với 3.5 (`.md` bị sửa tay) nhưng cho **chiều ngược lại**: Investigation `1.REQ` là Sheet dùng chung nhiều người (BA/Dev/phía Nhật) — ai đó có thể sửa trực tiếp trên Sheet (kể cả chỉ chỉnh layout) mà không qua `.md`. Trước mỗi lần ghi (cả Mode A lẫn Mode B), script fingerprint nội dung Description hiện tại trên Sheet, so với fingerprint đã lưu ở lần sync thành công gần nhất (`state["last_synced_sheet_hash"]`). Lệch → **dừng, exit code 5**, in link Sheet để BA tự xem trước khi quyết định, không ghi gì:

```bash
# BA xem lại Sheet, xác nhận đồng ý ghi đè bản trên Sheet bằng bản .md
python scripts/sync_req_to_sheet.py {ticket} --ack-sheet-edit
```

Chi tiết sự cố: [`fail-cases.md`](fail-cases.md) FC-08.

Sau khi ack, `ba_ack.hash` được lưu; các lượt sau **không cảnh báo nữa** với đúng nội dung đó. BA sửa tiếp lần nữa → cảnh báo lại (nội dung mới, chưa được xác nhận).

### 3.6 Ticket mới — khai spreadsheet ID

Không cần sửa script. Tạo `docs/tickets/{id}/sheet.json`:

```json
{ "spreadsheet_id": "1AbC..." }
```

### 3.7 Tự xác nhận sau khi ghi — không dựa vào "chạy không lỗi" (chốt BA 2026-08-12)

Lỗi thật: sửa `.md`, chạy `validate_requirements.py` PASS, quên chạy sync — không có gì báo Sheet đang cũ. `sync_req_to_sheet.py` giờ **tự đọc lại Sheet ngay sau khi ghi** và so với `.md` (nội dung REQ + Reference Documents), không phải chỉ tin việc gọi API không ném lỗi. Output luôn phải có dòng cuối `da doc lai Sheet — khop voi .md`; nếu không thấy dòng đó, hoặc thấy `[!] ... VAN LECH`, chưa được coi là xong.

Kiểm tra độc lập không cần sửa gì (vd. đầu buổi, hoặc nghi ngờ ai đó sửa tay): `python scripts/check_md_sheet_sync.py {ticket}` — đọc thẳng nội dung Description từng REQ# và URL từng Reference# ở cả hai phía rồi so, không suy đoán qua hash.

---

## Khi nào chạy sync

| Mode | Ghi / đọc `1.REQ` | Cột Update |
| ---- | ----------------- | ---------- |
| **Mode A Dev** | ✅ Sau gen `requirements.md` + ghi Q&A | ❌ **Không** tạo |
| **Mode B Dev** | ✅ Sau update `requirements.md` từ Q **Resolved / Done** | ✅ **Thêm** nếu có thay đổi REQ |
| **Pilot** | ✅ Có Investigation + không bỏ qua | Theo mode |
| **Bug** | ❌ — dùng `1.VN_Report`（`bug-template.md`） | — |

Không có link Investigation → gen repo only; **báo thiếu Sheet**.

---

## Cấu trúc tab `1.REQ`（template Investigation）

| Hàng | Cột | Nội dung |
| ---- | --- | -------- |
| 2 | B | `1. Requirements` |
| 3 | — | **Để trống** — không ghi link `requirements.md` |
| 4 | C～H hoặc C～I+ | Header — xem bảng layout bên dưới |
| 5+ | Theo layout | Mỗi REQ = **một hàng** |

### Layout header hàng 4

**Mode A — lần đầu（6 cột dữ liệu）**

| C | D | E | F | G | H |
| - | - | - | - | - | - |
| ID | 内容/Description | 優先度/Priority | Status | 備考/Notes | 記入日 |

**Sau Mode B — đã có cột Update（7+ cột）**

| C | D | E | F | G | H | I |
| - | - | - | - | - | - | - |
| ID | 内容/Description | **Update yyyy/mm/dd** | 優先度/Priority | Status | 備考/Notes | 記入日 |

Nhiều lần Mode B → thêm cột `Update …` liên tiếp trước Priority（E, F, …）.

**Không** ghi intro / mapping slide / notes nội bộ BA lên Sheet — chỉ các hàng REQ từ bảng `## 1. Requirements` (+ mục 2 Reference nếu script sync Reference). Skill **không** gen `## BA-ONLY` trong `.md`.

---

## Mapping cột（Mode A — không cột Update）

| Cột Sheet | Header | Nguồn `requirements.md` |
| --------- | ------ | ------------------------ |
| C | ID | Số REQ |
| D | 内容/Description | Ô Description（HTML → plain + bold runs） |
| E | 優先度/Priority | High / Normal / Low |
| F | Status | In Progress / Approved / … |
| G | 備考/Notes | 備考 |
| H | 記入日 | YYYY-MM-DD |

**Màu chữ cột Priority（tự động, chốt BA 2026-08-07）:** `High` → chữ **đỏ** (`#FF0000`); `Normal`/`Low` → chữ đen mặc định. Script `sync_req_to_sheet.py` (`priority_cell()`) tự tô, **không cần công thức conditional formatting thủ công**. Field mask riêng cho ô Priority — không ảnh hưởng màu chữ cột khác (Description, Notes…).

## Mapping cột（Mode B — đã thêm cột Update）

| Cột Sheet | Header | Nguồn |
| --------- | ------ | ----- |
| C | ID | Số REQ |
| D | 内容/Description | Master `.md`（bản mới nhất） |
| E（+） | Update yyyy/mm/dd | `Giữ nguyên` hoặc track-changes đầy đủ（§3 trên） |
| … | Priority / Status / Notes / 記入日 | Như Mode A, dịch phải |

---

## Convert Description（MD → Sheet）

### Bold

| Nơi | Bold |
| --- | ---- |
| **`.md` master** | **Chỉ** `<strong>` trên: tiêu đề MH, `Hiện tại:`, `Update:` — xem [`requirements-template.md`](requirements-template.md) §B |
| **Sheet `1.REQ` cột D** | **Bắt buộc** `scripts/sync_req_to_sheet.py` — Google Sheets API **`textFormatRuns`** bold đúng 3 phần |
| **MCP `update_sheet_values`** | Chỉ cập nhật **text** — **mất partial bold**; sau MCP phải chạy lại script sync |

**Nếu Sheet không in đậm:** kiểm tra `.md` đã có `<strong>Hiện tại:</strong>` / `<strong>Update:</strong>` chưa → chạy `validate_requirements.py` → chạy `sync_req_to_sheet.py {ticket}` (cần `scripts/credentials.json`).

### Sync command

```bash
python scripts/sync_req_to_sheet.py {ticket_id}
# OAuth lần đầu: scripts/token-sheets.json（scope spreadsheets + drive）
```

Master = `docs/tickets/{id}/requirements.md`. Script **không** tự ghi đè JP（VN） — chỉ convert HTML → plain + bold runs.

**Căn dọc:** tất cả cột dữ liệu = **MIDDLE**; MD dùng `vertical-align:middle` trên `<td>`.

### Plain text mapping

| MD | Sheet |
| -- | ----- |
| `<strong>…</strong>`（3 chỗ trên） | Text thường khi sync — bold = `textFormatRuns` |
| `<code>…</code>` | Text nguyên văn |
| `<br>` | Xuống dòng trong cùng ô |
| `&nbsp;&nbsp;•` | `  •`（indent bullet） |

Giữ cấu trúc **Hiện tại:** / **Update:** và bullet `•` **trong cột Description**.

### 備考（Notes）

| Ghi | Không ghi |
| --- | --------- |
| Hành vi UI đã chốt（giữ/reset filter…） | Q#, trace Q&A, mapping slide |
| | Nội dung chỉ BA cần — để `meta.md` / `qa-proposed.md` |

### Thứ tự hàng

Trước sync: sort REQ **High → Normal → Low**, **đánh lại ID** 1, 2, 3… — xem [`requirements-template.md`](requirements-template.md) §B / [`code-investigation.md`](code-investigation.md) §5.

---

## Mục 2 — Reference Documents

> Chi tiết trích link + heuristic Notes: [`reference-documents.md`](reference-documents.md).

| Cột Sheet | Header | Nguồn `requirements.md` |
| --------- | ------ | ------------------------ |
| C | # | Số thứ tự |
| D | URL | Link đầy đủ |
| G | 備考/Notes | Mô tả nội dung file（Mode A — 6 cột） |
| H | 記入日 | YYYY-MM-DD |
| G / H / I+ | 備考 / 記入日 | Dịch phải nếu đã có cột Update trước Priority |

- Vị trí: cuối tab `1.REQ`, sau tiêu đề `2. Reference Documents`.
- Script `sync_req_to_sheet.py` tự tìm hàng section 2; căn giữa dọc **MIDDLE**.
- **Không** ghi đè hàng Reference đã chốt khác URL trừ khi MD master đổi và BA refresh.

---

## Quy trình ghi Mode A / B

### Mode A

1. `list_sheets` → xác nhận tab **`1.REQ`**.
2. **Đọc toàn bộ hàng REQ hiện có**（C5+）. Nếu đã có Description / tiêu đề `AT00xx` do BA điền → **giữ khung số REQ + MH**; Mode A chỉ refine nội dung theo ticket/SRS/Q&A — **không** ghi đè thành cấu trúc khác（[`fail-cases.md`](fail-cases.md) FC-01）.
3. Đọc header hàng 4 — xác nhận **không** có cột Update（E = Priority）.
4. Sync REQ hàng 5+ — range theo layout; sau đó **blank các hàng REQ thừa**（ID còn nhưng Description trống / xóa nội dung hàng `n+1…` trong vùng template）để Sheet **không** còn REQ cũ.
5. Tóm tắt chat: link Investigation + tab **`1.REQ`** + số REQ（khớp `.md`）; **xác nhận không có cột Update**.

### Mode B

1. Update `requirements.md` từ Q Done/Rejected.
2. So từng hàng REQ: có delta không?
3. Nếu có delta → **insert cột** `Update yyyy/mm/dd` + điền `Giữ nguyên` (không đổi) hoặc track-changes đầy đủ (có đổi).
4. Sync lại **Description** + Priority/Status/Notes/記入日.
5. Tóm tắt chat: ngày cột Update + số REQ đổi / giữ nguyên.

**TH1 / không chắc**（layout lạ, đã có nhiều cột Update, ghi đè hàng chốt）→ **confirm BA**.

---

## Script `sync_req_to_sheet.py` — hành vi

| Tình huống | Hành vi |
| ---------- | ------- |
| Header E = Priority/優先度 | Layout **6 cột** — Mode A; **không** ghi ô Update trống |
| Header E（hoặc F…）= `Update …` | Layout **7+ cột** — ghi cột Update theo nội dung Mode B |
| Mode B insert cột | **Chưa tự động hoàn toàn** — agent/BA có thể insert header + delta thủ công hoặc mở rộng script; **bắt buộc tuân §3** khi ghi |

Detect layout: hàm `has_update_column()` đọc hàng 4 — **mặc định False**（không Update）trừ khi header chứa `Update` / `更新`.

---

## Payroll / file phụ

- Payroll heuristic: REQ ngắn trên `1.REQ` + link spec lương chi tiết ở **備考** — xem [`payroll-req-mode.md`](payroll-req-mode.md).
- Profile M/L cần sheet phụ `1a.`…: tạo tab theo [`requirements-template.md`](requirements-template.md) §D — **ngoài** scope sync bảng chính `1.REQ`.

---

## Không có MCP

Gen `requirements.md` + backup; báo BA paste thủ công lên `1.REQ` theo mapping trên — **Mode A: không cột Update**.
