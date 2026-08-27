# Ghi Q&A lên Investigation Sheet (Mode A — bắt buộc)

> **Chốt BA:** Mode A **tự động** điền câu hỏi JP lên Investigation Sheet, Status **`New`**（khớp pulldown）.
> **Requirements** tab **`1.REQ`**: **đồng bộ** từ `docs/tickets/{id}/requirements.md` — xem [`investigation-req-sync.md`](investigation-req-sync.md).
---

## Status Q&A（スターテス）

Dùng **đúng** các giá trị trên Investigation（dropdown / option có sẵn trên file）:

| Status | Ý nghĩa | Skill xử lý |
| ------ | ------- | ----------- |
| **New** | Câu hỏi mới gen / chưa xử lý | Mode A ghi mặc định; **không** update REQ |
| **Doing** | Đang hỏi / đang chờ / đang trao đổi | **Giữ nguyên**; **không** update REQ |
| **Resolved** | Đã có answer, sẵn sàng apply | Mode B → **update REQ** |
| **Done** | Đã chốt / đã apply xong | Mode B → **update REQ**（nếu chưa apply） |
| **Rejected** | Không làm / bỏ hướng đó | Mode B → **bỏ** phần xử lý tương ứng khỏi REQ（hoặc không thêm vào REQ） |

**Viết hoa chữ cái đầu**（`New` / `Doing` / …）— **khớp pulldown** trên Investigation; **không** viết hoa toàn bộ（`NEW`）.

**Không dùng** `Open` / `Closed` cho Q&A（trừ file cũ cần BA migrate — skill ghi **`New`** cho hàng mới）.

### Quy trình Mode B

```text
0. python scripts/qa_apply_tracker.py status {ticket} — lọc Q# thật sự CẦN ÁP
   (Q# đã áp trước đó + câu trả lời không đổi → bỏ qua, không đọc lại)
Đọc Sheet Q&A (chỉ nhóm CẦN ÁP + nhóm "Rejected sau khi đã áp")
  → Resolved hoặc Done + có 回答_JP（hoặc 回答_VN nếu BA chỉ định）→ update requirements.md
  → New hoặc Doing → bỏ qua
  → Rejected → rà REQ; gỡ / không apply nội dung liên quan câu hỏi đó
  → Answer mơ hồ → cảnh báo BA; không update REQ
Sau khi ghi requirements.md xong:
  python scripts/qa_apply_tracker.py mark {ticket} --q <id>… --req <id>…
```

**Vì sao cần bước 0/cuối (chốt BA 2026-08-25, #273969):** ticket nhiều Q&A, Status có thể đổi qua lại (BA/JP mở lại Doing rồi Resolved lần 2…) — đọc lại **toàn bộ** Sheet mỗi lần Mode B dễ bỏ sót hoặc áp trùng nội dung đã có. `qa_apply_tracker.py` lưu hash câu trả lời theo Q# vào `.skill-state.json` (sidecar nội bộ, **không** đụng `requirements.md`/`qa-proposed.md`/Sheet) — chỉ Q# có câu trả lời **mới hoặc đã đổi** so với lần áp gần nhất mới cần đọc lại. Chi tiết: `qa_apply_tracker.py` docstring + `fail-cases.md`.

Sau khi apply REQ thành công: **giữ** Status **Done**（hoặc Resolved → Done nếu team quy ước）— chỉ dùng giá trị trong pulldown: **New, Doing, Resolved, Done, Rejected**.

---

## Tab Q&A: một file `2.Q&A` hay tách `2a` + `2b`?

**Nguyên tắc: theo cấu trúc Investigation đã có — skill không tự đổi layout file.**

| Tình huống Investigation | Cách làm |
| ------------------------ | -------- |
| **Có tab `2b.Q&A (JP⇄VN)`**（± `2a.Q&A (VN⇄VN)`） | **Tách** — Mode A **chỉ ghi tab `2b`** |
| **Chỉ có tab `2.Q&A`**（một sheet gộp VN+JP） | **Gộp** — Mode A ghi cột **`質問_JP`** (+ metadata); **để trống** `質問_VN` |
| **Chưa có tab Q&A nào** | **`add_sheet`** tạo **`2b.Q&A (JP⇄VN)`**（chỉ tab JP; **không** tạo `2a` ở Mode A） |

### Khi nào team dùng tách vs gộp?（tham khảo — không ép đổi file cũ）

| | Tab **`2.Q&A` gộp** | Tab **`2a` + `2b` tách** |
| - | ------------------- | ------------------------ |
| Thường gặp | Ticket S/M; Q&A ít; template gộp VN+JP một chỗ（vd. #259352, #273541） | Ticket M/L; Q&A nhiều; tách rõ JP khách vs VN nội bộ（vd. #259356） |
| Mode A skill | Ghi **cột JP** trên `2.Q&A` | Ghi **tab `2b` only** |
| `2a` | VN hỏi **sau** khi REQ chốt — **BA/Dev/TE** điền thủ công; skill **không gen** Mode A | Cùng — tab riêng cho VN↔VN |

**Tóm lại:** Skill **không** quyết định tách/gộp theo độ lớn ticket — **đọc `list_sheets` và bám template file**. Chỉ khi file **trống** tab Q&A mới **tạo `2b`**.

---

## Khi nào chạy

| Mode | Ghi / đọc Sheet Q&A |
| ---- | ------------------- |
| **Mode A** | ✅ Ghi câu hỏi JP, Status **`New`** |
| **Mode B** | Đọc **Resolved / Done** → update REQ; **Rejected** → bỏ xử lý |
| **Pilot** | Ghi Sheet + `qa-proposed.md` trừ khi BA nói bỏ qua |

---

## Lấy Investigation

1. Redmine **`調査ファイル (Investigation File)`** → `spreadsheet_id`.
2. Không có link → gen `requirements.md` + `qa-proposed.md`; báo thiếu Sheet.

---

## Cột chuẩn（tab `2b` hoặc `2.Q&A`）

Hàng 1–2: header. Dữ liệu Mode A từ **hàng 3**.

| Cột | Header JP | Mode A |
| --- | --------- | ------ |
| A | # | 1, 2, 3… |
| B | 画面ID | AT00xx |
| C | 優先度 | High / Normal / Low |
| D | 質問者 | Trống hoặc `Cursor` |
| E | 日付 | YYYY-MM-DD |
| F | スターテス | **`New`**（pulldown: New / Doing / Resolved / Done / Rejected） |
| G | 仕様書変更 | Trống |
| H | 質問_VN | **Trống**（Mode A） |
| I–J | 回答_VN, 回答者_VN | Trống |
| K | **質問_JP** | Nội dung câu hỏi JP |
| L–M | 回答_JP, 回答者 | Trống |
| N | 備考 | Trống |

---

## Quy trình ghi Mode A（chốt BA 2026-08-12 — thêm bước ①.5 và ⑤.5 bắt buộc）

1. `list_sheets` → chọn tab theo bảng trên.
2. Đọc tab — không ghi đè hàng **Resolved / Done / Rejected** đã có nội dung / answer.
3. TH1 / không chắc → confirm BA.
4. Viết bảng `## Câu hỏi JP` vào `qa-proposed.md` **trước** — đây là bản chuẩn để validate, không viết thẳng lên Sheet rồi mới backup ngược lại.
5. **`python scripts/validate_qa.py qa-proposed.md` — BẮT BUỘC, ERROR = 0 mới được ghi lên Sheet.** Bắt tiếng Anh chen JP (vd. lỗi thật `User Detail` — BA review 2026-08-12), cảnh báo ngắt dòng/kính ngữ.
6. `update_sheet_values` — **append** hàng trống, nội dung y hệt bản đã validate ở bước 5 (không sửa tay khác đi sau khi validate).
7. **`python scripts/color_qa_priority.py {ticket_id}`** — tô đỏ cột 優先度 `High`, phải chạy dù ghi qua MCP hay script; Sheet có thể có banding sẵn khiến một số hàng "High" hiện đen nếu bỏ qua bước này.
8. Backup `qa-proposed.md` (đã có từ bước 4, xác nhận khớp Sheet).
9. Tóm tắt: link Sheet + số câu + Status New.

**Không báo Q&A xong nếu thiếu bước 5 hoặc 7** — tương đương việc không được báo REQ xong khi `validate_requirements.py` chưa PASS.

---

## Requirements — sync tab `1.REQ`（Dev）

| Artifact | `1.REQ` Sheet | Repo |
| -------- | ------------- | ---- |
| Requirements | ✅ Mode A/B Dev（sync bảng REQ） | `requirements.md`（master） |
| Q&A JP | ✅ Mode A | `qa-proposed.md` |

Chi tiết mapping cột + convert HTML: [`investigation-req-sync.md`](investigation-req-sync.md).
---

## Pilot

Có Investigation + không bỏ qua → ghi Sheet + `qa-proposed.md`.  
`Pilot … không ghi Investigation` → chỉ file repo.
