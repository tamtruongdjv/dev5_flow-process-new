# Template — Requirements (`.md` master)

Master REQ = Markdown. Sheet Investigation tab **`1.REQ`**: **đồng bộ bảng REQ** từ `requirements.md` — xem [`investigation-req-sync.md`](investigation-req-sync.md).

Path:

```text
docs/tickets/{redmine-id}/
  requirements.md      ← bảng REQ (team VN / Dev·TE đọc bản đã chốt)
  meta.md              ← profile/flags (BA)
  1a-….md              ← khi cần
```

---

## Nội dung `requirements.md`（chốt BA 2026-08-21）

**Không** gen khối `## BA-ONLY` trong `requirements.md` — file chỉ gồm:

| # | Section | Ai đọc |
| - | ------- | ------ |
| — | Tiêu đề `# Requirements — Redmine #{id}` (+ HTML comment payroll nếu Hướng A) | — |
| **1** | **## 1. Requirements** — bảng REQ | Dev / TE / BA |
| **2** | **## 2. Reference Documents** — link Figma/slide/spec | Dev / TE / BA |

Ghi chú nội bộ BA (DELTA, Phase B, open Q#, phạm vi ngoài scope, trạng thái SRS, mapping slide chi tiết) → **`meta.md`** và/hoặc **`qa-proposed.md`** — **không** nhét vào `requirements.md`.

Sheet `1.REQ` vốn **không** sync khối BA-ONLY (nếu file cũ còn sót). Ticket cũ còn `## BA-ONLY` → gỡ khi Mode B / khi BA nhờ sạch file; ticket mới **không** tạo.

---

## A. Một bảng duy nhất (giống Google Sheet)

Toàn bộ REQ trong **một** bảng HTML. **Mỗi REQ = một hàng**; toàn bộ chi tiết (Hiện tại / Update / …) nằm trong ô **内容/Description** của hàng đó — không viết prose ngoài bảng.

### CRITICAL — không để preview vỡ bảng

Nhiều viewer Markdown (kể cả Cursor) **phá** `<table>` nếu trong `<td>` có:

- dòng trống (blank line), hoặc
- block Markdown (`**…**` xuống dòng kiểu MD).

→ Trong ô Description dùng **HTML thuần một khối**: `<strong>`, `<br>`, `&nbsp;&nbsp;•`, `<code>`. **Không** để dòng trống giữa các thẻ trong `<tbody>`.

### Độ rộng cột (Description lớn)

```html
<table style="width:100%; table-layout:fixed; border-collapse:collapse">
<colgroup>
  <col style="width:4%" />   <!-- ID -->
  <col style="width:58%" />  <!-- Description — rộng nhất -->
  <col style="width:8%" />   <!-- Priority -->
  <col style="width:10%" />  <!-- Status -->
  <col style="width:12%" />  <!-- Notes -->
  <col style="width:8%" />   <!-- 記入日 -->
</colgroup>
```

Đồng thời gắn `width="58%"` (và % tương ứng) trên từng `<th>` / `<td>`.

| Nơi xem | Kỳ vọng |
| ------- | ------- |
| **Cursor preview** | Thường **bỏ qua** width → cột nhìn gần bằng nhau (hạn chế viewer) |
| **GitHub** | Thường **tôn trọng** `table-layout:fixed` + `colgroup` / `width` hơn Cursor — Description rộng rõ hơn |
| **Không chắc 100%** | GitHub sanitize CSS theo thời gian; nếu vẫn đều: team VN xem Investigation Sheet (cột Description kéo tay) hoặc accept auto-layout theo nội dung dài trong ô Description |

Skill **luôn** emit `colgroup` + `width` như trên; không dựa vào Cursor preview để đánh giá độ rộng.

### Status (không Draft)

| Status | Khi |
| ------ | --- |
| In Progress | Còn confirm / Q Open / rủi ro |
| Approved | Đủ triển khai, hết confirm, rủi ro thấp |
| Rejected / Deferred | Hủy / tách ticket |

---

## B. Skeleton trong ô Description（format skill — bullet）

**Tiêu đề:** `AT00xx 名称 (VN)` — không thêm tên option/pulldown.

**Bold（`<strong>`）— bắt buộc 3 chỗ** — xem [`writing-rules.md`](writing-rules.md) § Bold + sync [`investigation-req-sync.md`](investigation-req-sync.md):

| Phần | Bold? |
| ---- | ----- |
| Dòng tiêu đề MH（vd. `AT0029 休暇履歴 (lịch sử nghỉ)`） | ✅ |
| Nhãn **`Hiện tại:`** | ✅ |
| Nhãn **`Update:`** | ✅ |
| Bullet body | ❌ |

**Văn phong** — xem `writing-rules.md` § Văn phong: VN `(…)`; JP item `「…」`; số chữ số; chấm cuối chỉ câu đủ S+V.

```html
<td style="vertical-align:middle"><strong>AT0029 休暇履歴 (lịch sử nghỉ)</strong><br><br><strong>Hiện tại:</strong><br>• …<br><br><strong>Update:</strong><br>• Thêm pulldown …<br>&nbsp;&nbsp;• 「option A」 — default<br>• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện</td>
```

Không dùng markdown block + blank line bên trong `<td>`.

### Tách REQ

> **Canonical:** [`req-structure.md`](req-structure.md) — đọc trước khi quyết số hàng REQ.

#### Hai nhánh Mode A

| Nhánh | Rule |
| ----- | ---- |
| **Có draft BA** trên `1.REQ` | Bám số REQ + MH của BA; refine Description — **không** tự tách/gộp（FC-01） |
| **Ticket mới**（Sheet trống） | Gen từ impact matrix + SRS — **không** mirror blind ticket Released（FC-03） |

#### Quy tắc tách（decision tree）

```text
MH impact「Có」?
  └─ Có → tối thiểu 1 REQ（tiêu đề AT00xx）
       └─ Trên màn đó có ≥2 cụm thay đổi độc lập?
            ├─ Có → n REQ cùng tiêu đề AT00xx（#273541: 3 pulldown AT0029）
            └─ Không → 1 REQ（UI + logic + NFR = bullet trong Update）
```

| Ví dụ **đúng** | Ví dụ **sai** |
| -------------- | ------------- |
| #272614: AT0073 + AT0029 = **2 REQ**（2 MH） | #272614 lỗi: **3× AT0073** cùng 出力単位 |
| #273541: **3 REQ** AT0029 — 3 pulldown khác nhau | Tách UI / output file / NFR thành 3 REQ cùng MH |
| NFR ticket JP → bullet trong REQ AT0073 | REQ riêng「hiệu năng」 |

- Edge case（xuyên ngày, xuyên tháng, sort）→ đặt REQ filter / output liên quan nhất.
- **Test nhanh:** gộp 2 REQ → Description quá dài / 2+ chủ đề không liên quan → nên tách; hai REQ **copy-paste** cùng Hiện tại/Update → **gộp**.

### Text mô tả pulldown & định dạng

- Mỗi pulldown mới: bullet riêng + `<code>` **nguyên văn JP** từ slide/Figma.
- Đổi format cột: ghi rõ **kiểu dữ liệu**（số vs chuỗi）— không「số / text」.

### 備考 vs Description

| Nội dung | Chỗ ghi |
| -------- | ------- |
| Hành vi UI（giữ/reset filter, …） | **備考**（sau Q&A Mode B） |
| Logic export / filter / cột | **Update** bullets |
| Phạm vi toàn bộ BV | Bullet cuối **Update** |
| Trace Q&A（Q1, Q8 Done, …） | **Chỉ BA** — `meta.md` / `qa-proposed.md`; **không** ghi cột **備考** trên Sheet `1.REQ` |

### Thứ tự & 優先度

| Rule | Chi tiết |
| ---- | -------- |
| **Sắp xếp hàng** | **High** → **Normal** → **Low**; **đánh lại ID** 1, 2, 3… sau khi sort |
| **Gán High / Normal** | Dựa **code investigation** + impact（[`code-investigation.md`](code-investigation.md) §5）— không gán mặc định toàn High |

---

## C. Không tạo REQ “chỉ scope / NFR”

Ví dụ **sai:** REQ riêng “áp dụng cho tất cả các bệnh viện”.  
**Đúng:** mỗi REQ chức năng có bullet trong **Update:** `• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện` (không chấm cuối — cụm, không phải câu đủ S+V; nếu có nhiều loại report/feature cùng nhóm, nêu thêm `đối ứng cho tất cả các loại {report/feature} đang có trên màn hình` + liệt kê cụ thể, xem writing-rules.md).

---

## D. Profile → file phụ

| Profile | |
| ------- | - |
| S | Chỉ bảng trong `requirements.md` |
| M/L | + `1a.`… khi bảng Description không đủ chỗ |

---

## E. Mode A / B — `.md` vs Sheet `1.REQ`

> **Phân biệt:** nhãn **`Update:`** trong ô Description ≠ cột Sheet **`Update yyyy/mm/dd`**. Xem [`investigation-req-sync.md`](investigation-req-sync.md).

| Mode | `requirements.md` | Sheet `1.REQ` |
| ---- | ----------------- | ------------- |
| **A** | Bảng REQ (+ mục 2 Reference); Description có **`Hiện tại:`** + **`Update:`** (trừ payroll Hướng A) | Sync **6 cột** — **không** cột Sheet Update |
| **B** | Update Description từ Q Closed; Status | Sync Description mới; **thêm** cột `Update yyyy/mm/dd` nếu REQ đổi — `Giữ nguyên` / gạch + xanh |

Chi tiết thuật ngữ: `writing-rules.md` + [`terminology.md`](terminology.md) (sync tay với GenSpec).

---

## F. Mục 2 — Reference Documents

Sau **## 1. Requirements**, thêm **## 2. Reference Documents** — bảng 4 cột `# | URL | 備考/Notes | 記入日`.

| Rule | Chi tiết |
| ---- | -------- |
| **Nguồn** | Link Figma, slide, spec sheet/doc, payroll… BA đính kèm trên Redmine / ticket |
| **Notes** | Mô tả nội dung file（vd. `Design Figma AT0029`, `File spec tính lương`）— [`reference-documents.md`](reference-documents.md) |
| **記入日** | Ngày BA đính kèm hoặc ngày skill thêm |
| **Handoff VN** | **Giữ** mục 2 — link design/spec cho Dev/TE |
| **Sync Sheet** | Cuối tab `1.REQ` — [`investigation-req-sync.md`](investigation-req-sync.md) |

Skeleton HTML: xem [`reference-documents.md`](reference-documents.md) § Cấu trúc.
