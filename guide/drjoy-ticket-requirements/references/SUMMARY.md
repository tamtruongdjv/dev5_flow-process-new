# Phase 0 — TỔNG HỢP TEMPLATE (cập nhật 2026-07-29)

> Đọc file này trước. Router: `ticket-type-router.md`. Chi tiết: `CURRENT-STATE.md`, `requirements-template.md`, `investigation-req-sync.md`, `qa-template.md`, `hybrid-architecture.md`, `writing-rules.md`, `terminology.md`, `web-mobile-mapping.md`, `bug-template.md`, `srs-update-flow.md`, `payroll-req-mode.md`, `config.example.md`.

## Trả lời BA đã đủ chưa?

**Đủ để vận hành Mode A/B theo template đã chốt**（kể cả 4 phần Web↔Mobile / Bug / Spec-delta / Payroll）. Còn điểm kỹ thuật implement (MCP Sheet, merge thật) và vài open question — xem `CURRENT-STATE.md` §14 / chat BA.

---

## 1. Phạm vi skill

| Trong scope | Ngoài scope |
| ----------- | ----------- |
| `requirements.md` (+ file phụ `1a-…md`) | `0.DoD`, DEV, WBS, Test Plan, Selftest, Git… |
| Tab **`1.REQ`** Investigation — **sync bảng REQ Dev** | Tự điền Bug 3.x/4 trừ lệnh BA |
| Bug draft Sheet `1.VN_Report`（Mode A: 1.1+1.2; mục 2 draft có điều kiện） | Ghi đè Sheet không chắc không hỏi BA |
| Q&A Investigation (`2a` / `2b`) — **Mode A tự ghi Sheet** | Màn **chưa** có `docs/specs/at00xx.md` → GenSpec |
| Update SRS `docs/specs/` khi BA lệnh（đúng item; không file delta riêng） | Dịch sheet spec tính lương chi tiết（BA） |
| Merge SRS khi BA lệnh sau release | Bịa Mobile khi mapping trống |
| Web↔Mobile đọc Sheet **live** mỗi lần phân tích | |
| Thuật ngữ: `terminology.md` | Bảng thuật ngữ lệch GenSpec |

**Trigger:** Mode A `Phân tích ticket #…` / Mode B `Áp dụng Q&A #…` / `Merge spec #…` · `Update spec #…` / lệnh Bug phần BA.

---

## 2. Kiến trúc output

| Artifact | Nơi | Ai đọc |
| -------- | --- | ------ |
| REQ master | Repo `docs/tickets/{id}/requirements.md` | Dev / TE (team VN) / BA VN |
| File phụ REQ | `1a-export-spec.md`, … (mirror sheet `1a.`…) | Dev / TE (team VN) |
| Q&A | Google Sheet Investigation **đã gắn Redmine** | BA + JP |

- Có Investigation → sync REQ tab **`1.REQ`** + ghi Q&A; link master `requirements.md` ở hàng 3; tự thêm sheet phụ `1a.` / `1b.`… khi cần.
- Q&A tabs: đã có `2a`+`2b` → dùng; chưa đủ → **tự tạo** 2 sheet.
- **Chưa có** Investigation → vẫn gen `requirements.md`; **báo rõ** chưa có Sheet Q&A.

---

## 3. Profile & flags

- Cursor **tự chọn** S / M / L + bật flags (`has_figma`, `needs_srs_update`, `needs_detail_sheets`, …).
- **Không** hỏi BA confirm Profile.
- Sheet/file phụ theo design: **không** format cứng nội dung; chỉ quy ước tên `1a.` / `1b.` / `1c.` + English ngắn.

---

## 4. Template REQ (`.md`)

- **Một bảng HTML** giống Sheet; mỗi REQ một hàng; Description chi tiết **trong ô** (HTML `<br>` / `&nbsp;&nbsp;•` — không blank line trong `<td>`)
- **Cấu trúc REQ / tách hàng:** [`req-structure.md`](req-structure.md) — mặc định 1 REQ/MH; nhiều REQ cùng MH chỉ khi ≥2 cụm độc lập; ticket mới gen từ matrix（không mirror blind Released）; có draft BA → bám khung.
- **Nhãn `Update:`** trong Description: luôn có từ Mode A. **Cột Sheet `Update yyyy/mm/dd`:** chỉ sau Mode B khi REQ đổi — `Giữ nguyên` / gạch + xanh.
- Mode A: + khối **BA-ONLY**. Mode B handoff team VN: **chỉ bảng REQ**.
- Không REQ riêng cho scope NFR; ghi 「Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện」 trong từng REQ chức năng.
- Thuật ngữ: **thỏa mãn**; không 「thỏa」; không 「standard/facility」; không 「cải sửa」 (dùng sửa đổi / thay đổi / Update).

---

## 5. Template Q&A

- Production: Investigation. Pilot: file tạm BA check.
- Mode A: chỉ **`2b`**, câu hỏi **đã mang đề xuất** (không tách 質問/提案, không 「（質問）」, không → REQ#); desu/masu.
- VN đọc REQ đã chốt; hỏi sau → `2a`.
- Mode B: **Resolved / Done** → update REQ; **Rejected** → bỏ xử lý; **New / Doing** → không update

---

## 6. Việc BA làm thủ công

| Bắt buộc | Tuỳ / review |
| -------- | ------------ |
| Trigger Mode A / Mode B | Review & sửa REQ / bug-report |
| Bug mục **2**; Bug **3.4/3.5/4** khi lỗi BA | Override Priority/Status |
| Trả lời / gửi Q&A trên Sheet | Gắn link spec tính lương chi tiết |
| **TH1:** Confirm trước khi skill update bản đã có | **Update SRS** in-place: BA lệnh rõ |
| | Sync terminology hai skill khi đổi từ |

### An toàn khi chỉ định ticket (chốt trong SKILL.md)

1. **Lần đầu nhưng đã có REQ/Q&A:** rà Q chưa done cần update → **confirm BA** trước khi sửa.  
2. **Đã chỉ định trước đó:** apply Q **Resolved/Done** → REQ; **Rejected** → bỏ xử lý.  
3. **Không ghi đè bừa**; chưa chắc → hỏi BA.

Skill đã cài: `.cursor/skills/drjoy-ticket-requirements/SKILL.md`

---

## 7. Bổ sung chốt (BA 2026-07-27 chiều)

| # | Quyết định |
| - | ---------- |
| Sheet `1.REQ` | **Sync bảng REQ** từ `requirements.md` + link master（master vẫn là `.md`） |
| Tab Q&A | Có sẵn `2a`+`2b` → dùng luôn. Chỉ còn 1 sheet / thiếu → **Cursor tự tạo** `2a` + `2b` |
| Approved | Cursor **tự** gắn khi REQ đủ triển khai, hết confirm, rủi ro thấp |
| Tab Q&A | **Bám template Investigation** — `2b` riêng hoặc `2.Q&A` gộp; trống → tạo `2b` |
| Q&A Status | **New** (Mode A) / Doing / Resolved / Done / Rejected — khớp pulldown |
| Sau Mode B | Resolved/Done đã apply → REQ updated; Rejected → gỡ xử lý |
| BA answer mơ hồ | **Cảnh báo** BA; **không** update REQ |

## 8. Checklist kỹ thuật (Giai đoạn implement)

- [ ] Path `docs/tickets/{id}/`
- [ ] MCP/script: tạo tab Sheet + ghi ô + đổi Status Q&A → Closed
