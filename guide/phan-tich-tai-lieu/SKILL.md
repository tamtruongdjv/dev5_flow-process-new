---
name: phan-tich-tai-lieu
description: >
  Giai đoạn 1 — Requirement Study ONLY: phân tích REQ, bóc tách IPO, Q&A, regression,
  review logic Viewpoint vs spec, và re-check nhanh khi REQ chỉ update một phần (delta,
  không cần study lại từ đầu). Mode: study | review-vp | delta (hỏi nếu không rõ).
  Dùng ngay khi user đưa REQ/PRD/PDF/User Story/mockup/spec Dev và muốn study, phân tích,
  bóc tách IPO/logic, tìm mâu thuẫn hoặc thiếu sót, xác định vùng regression, review logic
  Viewpoint vs REQ / coverage / Q&A blocking, hoặc khi REQ vừa được BA/PO sửa một phần và
  cần so sánh nhanh bản cũ/mới. Do NOT write when user wants Viewpoint table, Test Case,
  CSV/Sheet TC, or Bug Report — use skill viet-viewpoint-testcase (giai đoạn 2).
---

# Phân tích tài liệu

> Mục lục: [setup](references/setup.md) · [config](references/config.md) · [report-templates](references/report-templates.md) · [self-check](references/self-check.md) · [scripts](scripts/README.md)

## 1. Modes (chọn 1 trước khi làm)

Xác định mode từ yêu cầu user. **Không rõ → hỏi 1 câu** rồi mới chạy.

| Mode | Khi nào | Làm gì | Không làm |
|------|---------|--------|-----------|
| `study` | Study / phân tích REQ mới | Workflow §3.1 → [report-templates](references/report-templates.md) A–D; [self-check](references/self-check.md) A | Không viết Viewpoint/TC |
| `review-vp` | Review **logic** Viewpoint vs REQ | Workflow §3.2 → report-templates E; self-check B | Không rewrite VP; không viết TC |
| `delta` | Đã có bản study/review; BA/PO chỉ sửa **một phần** | Workflow §3.3 → report-templates F; self-check C | Không phân tích lại phần không đổi |

**Nhận diện nhanh:** “study / IPO / phân tích REQ” → `study`; “review Viewpoint / đối chiếu VP” → `review-vp`; “REQ vừa sửa một phần / so sánh cũ–mới / đã study rồi” → `delta`.

**Auto-pick `delta` (không hỏi lại)** khi đủ: (1) đã có báo cáo study/review trước, và (2) Sheet chỉ có đoạn màu/gạch mới hoặc user chỉ rõ “đổi chỗ X”. Không chắc → hỏi, hoặc mặc định `study`.

**Skill này vs giai đoạn 2**

| User muốn | Skill |
|-----------|-------|
| Study / IPO / regression / Q&A / review **logic** VP vs REQ | `phan-tich-tai-lieu` |
| Viết/review format Viewpoint · TC · CSV/Sheet · Bug Report | `viet-viewpoint-testcase` |

User xin Viewpoint/TC → **dừng**, handoff `viet-viewpoint-testcase` (hoặc chỉ tóm tắt study làm input).

Tuỳ biến (màu Sheet, ngưỡng DT, depth, ngôn ngữ, baseline phút): [config.md](references/config.md).

---

## 2. Phạm vi & anti-patterns

### In scope
- Phân tích REQ (PRD, PDF, User Story, mockup, screenshot, spec Dev).
- Bóc tách IPO / decision table / state (khi applicable); UI vs tài liệu; mâu thuẫn / thiếu sót.
- Review **logic** Viewpoint vs REQ (coverage, mâu thuẫn, Q&A blocking).
- Phạm vi test, regression, **hướng** kiểm thử — **không** viết TC chi tiết.

### Out of scope (CẤM)
- Bảng Viewpoint `Input | Output | Priority`; TC Steps/Expected; CSV/Sheet TC; Bug Report.
- Review **format** dòng VP/TC, map VP→TC, priority → dùng `viet-viewpoint-testcase`.

### Anti-patterns
- Viết Viewpoint/TC trong giai đoạn 1.
- Chỉ đọc values Sheet (bỏ màu/gạch) → đọc [req-sheet-format.md](references/req-sheet-format.md).
- Suy luận business rule / message chưa spec → đưa **Q&A**, không bịa.
- Handoff khi `validate_report` Fail hoặc còn Q&A blocking chưa trả lời.
- PII / credential / path máy cá nhân trong báo cáo.

**Trước Done / handoff:** `python scripts/validate_report.py <báo-cáo.md> --mode …` → Pass, rồi [self-check](references/self-check.md).

---

## 3. Workflow

### 3.1 Mode `study`

```
Study Progress:
- [ ] 1. Đọc tổng quan (mục tiêu, màn, user, môi trường)
- [ ] 2. Sheet? → req-sheet-format trước khi chốt logic
- [ ] 3. Chốt phạm vi In / Out / Cần BA confirm
- [ ] 4. IPO (§4.1)
- [ ] 5. Decision Table (§4.2) nếu applicable
- [ ] 6. State Transition (§4.3) nếu có vòng đời
- [ ] 7. Regression (§4.4)
- [ ] 8. Q&A & ambiguity (§4.5 + §5)
- [ ] 9. Báo cáo A–D + Ước lượng thời gian; depth theo config (auto-pick quick nếu đủ ĐK)
- [ ] 10. validate_report --mode study → self-check A
```

### 3.2 Mode `review-vp`

1. Sheet? → [req-sheet-format.md](references/req-sheet-format.md); bỏ strikethrough; ưu tiên đoạn màu.
2. Đọc từng dòng Viewpoint (Input/Output).
3. Đối chiếu REQ / mockup / spec Dev / study report.
4. Issue: logic sai · thiếu coverage · mâu thuẫn · typo nghĩa.
5. Q&A: VP giả định rule chưa spec.
6. Output mục E + Ước lượng thời gian → `validate_report --mode review-vp` → self-check B. **Không** rewrite bảng VP.

### 3.3 Mode `delta`

Chỉ khi **đã** study/review trước đó và chỉ một phần spec đổi.

1. Tách đoạn cũ vs mới (Sheet: gạch bỏ / màu update; nguồn khác không tách được → hỏi user).
2. Khoanh IPO / DT / state chạm phần đổi; phần không đổi = “giữ nguyên”.
3. Regression phát sinh thêm (§4.4).
4. Chỉ Q&A mới; không hỏi lại Q&A cũ còn hiệu lực.
5. Output mục F + Ước lượng thời gian → `validate_report --mode delta` → self-check C.

---

## 4. Kỹ thuật (đọc khi chạy bước tương ứng)

### 4.1 IPO

| Thành phần | Ghi gì |
|------------|--------|
| **Input** | Trường, nút, upload, filter, dropdown, điều kiện tiên quyết |
| **Process** | Validate, ràng buộc, công thức, logic, message lỗi (nếu spec có) |
| **Output** | UI, toast/popup, DB, export/import, ảnh hưởng tháng/jobtype khác |

### 4.2 Decision Table / ma trận combo

**Khi** ≥2 điều kiện độc lập kết hợp (ngưỡng: [config.md](references/config.md) mục 2). Feature đơn giản → ma trận ngắn 3–5 combo.

### 4.3 State Transition

**Chỉ khi** object có vòng đời rõ. Không áp dụng setting ON/OFF tĩnh.

### 4.4 Regression

Module/màn cũ bị ảnh hưởng; CSV format cũ vs mới; migration; item system-fixed đổi gì.

### 4.5 Yêu cầu ẩn

| Được suy luận | → Q&A (không suy luận) |
|---------------|------------------------|
| Mất mạng / timeout khi save | Business rule chưa ghi |
| 2 user save đồng thời | Message lỗi cụ thể chưa spec |
| Encoding / round-trip CSV | Phạm vi màn out of scope |

### 4.6 Góc nhìn phân tích (bullet — không phải Viewpoint)

Luồng nghiệp vụ · Biên & edge · Dữ liệu & persistence · Phân quyền · UI & môi trường.  
**Không** dùng bảng `Input | Output | Priority`.

---

## 5. Tư duy phản biện

- Ambiguity → **Q&A**. UI vs PRD lệch → lỗi/thiếu tài liệu.
- Đối chiếu chéo: REQ · design · CSV template · message Dev.
- Ghi trường **cần validate** vs **không validate**.

---

## 6. Output & Done

| Mode | report-templates | self-check |
|------|------------------|------------|
| `study` | A (+ B/C nếu applicable) + D | A |
| `review-vp` | E (+ D nếu handoff) | B |
| `delta` | F (+ D nếu handoff) | C |

```bash
python scripts/validate_report.py <báo-cáo.md> --mode study|review-vp|delta [--depth quick]
```

Mẫu ẩn danh: [worked-example.md](references/worked-example.md). Setup Python: [setup.md](references/setup.md).

### References

| File | Khi đọc |
|------|---------|
| [setup.md](references/setup.md) | Cài Python, chạy validate lần đầu |
| [config.md](references/config.md) | Tuỳ biến convention / depth / baseline phút |
| [report-templates.md](references/report-templates.md) | Cấu trúc báo cáo A–F |
| [worked-example.md](references/worked-example.md) | Mẫu study / review-vp / delta |
| [self-check.md](references/self-check.md) | Checklist trước Done |
| [req-sheet-format.md](references/req-sheet-format.md) | Google Sheet: màu / gạch bỏ |
| [scripts/README.md](scripts/README.md) | validate_report + fixture |
