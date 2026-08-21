# REQ → Q&A — Decision audit（góc BA senior）

> **Chốt BA (2026-08-03):** Q&A **không** sinh từ checklist cố định（「luôn hỏi tên file」）.  
> Mỗi ticket **sửa khác nhau** → cụm câu hỏi **khác nhau**.  
> Cách cover đủ: **trace khoảng trống quyết định** từ **nội dung REQ + thay đổi thực tế** — checklist A～F chỉ là **lưới an toàn phụ**, không thay bước này.

---

## 1. Có đảm bảo cover đủ Q&A cho mọi REQ không?

**Không cam kết 100%** mọi edge case hiếm — BA review vẫn bắt buộc.

Skill **chuẩn hóa tư duy BA senior** qua **Decision audit** + cổng chất lượng:

| Đảm bảo được | Không cam kết |
| ------------ | ------------- |
| Mọi bullet REQ **chưa chốt** → có Q hoặc ghi「Không hỏi」+ căn cứ | Mọi quyết định nghiệp vụ hiếm KH chưa từng gặp |
| Không có Q **orphan**（hỏi ngoài phạm vi ticket） | Draft hoàn hảo zero-touch BA |
| Không có REQ ghi「theo Q&A #N」mà **thiếu Q #N** | Thay hoàn toàn kinh nghiệm domain BA |
| Bảng traceability bắt buộc trong `qa-proposed.md` | |

**Kỳ vọng:** agent draft Q&A **khớp phạm vi thay đổi ticket**; BA chỉnh / bổ sung edge case — không soạn lại từ trắng.

---

## 2. Hai lớp cover（thứ tự bắt buộc）

```text
Lớp 1 — DECISION AUDIT（chính — ticket-specific）
  → từ thay đổi ticket + draft REQ → mỗi điểm Dev không tự quyết → Q

Lớp 2 — CHECKLIST A～F / impact F～J（phụ — domain pattern）
  → quét xem có pattern hay sót không — CHỈ áp dụng mục liên quan ticket
```

| Lớp | Vai trò | Sai lầm hay gặp |
| --- | ------- | --------------- |
| **1 Decision audit** | Cover **đúng nội dung ticket này** | Bỏ sót ファイル名 vì không trace từ「thêm option export gộp file」 |
| **2 Checklist** | Nhắc pattern domain（filter, approve, 帳票…） | Coi checklist = đủ → hỏi PDF / hỏi thiếu vì không trace REQ |

---

## 3. Quy trình BA senior — 5 bước Mode A

```text
① Xác định DELTA — ticket thay đổi gì so với hiện tại?（1–3 câu entity + behavior）
② Impact matrix — MH × thao tác「Có」
③ Draft REQ — Hiện tại / Update từng MH
④ DECISION AUDIT — §4（bắt buộc, ghi qa-proposed.md）
⑤ Checklist A～F — chỉ mục LIÊN QUAN delta; bổ sung Q nếu audit thiếu
```

**Thứ tự quan trọng:** draft REQ **trước** audit; audit **trước** khi coi checklist xong.

---

## 4. Decision audit — cách làm（cốt lõi）

### 4.1 Câu hỏi gốc（mỗi bullet Update / hành vi mới）

> **Dev/TE implement bullet này mà không hỏi KH — có bị kẹt không?**  
> **Có** → gen Q. **Không**（đã chốt ticket/slide/code）→ ghi「Đã chốt」+ căn cứ. **Ngoài scope** →「Không hỏi」+ lý do.

### 4.2 Trace downstream（BA senior — không checklist cố định）

Từ **DELTA** ticket, tự hỏi **nhánh phụ thuộc** — chỉ nhánh **ticket thực sự kéo theo**:

| Nếu DELTA là… | Nhánh thường cần quyết định（chỉ hỏi khi REQ chưa chốt） |
| ------------- | -------------------------------------------------------- |
| Thêm **option / pulldown / radio** UI | Label JP, default, text mô tả; giữ/reset khi đổi loại / rời màn |
| Đổi **cách export / output** | Cấu trúc file; granularity dòng/sheet/user; tên file / tên sheet / ZIP vs xlsx; sort; edge data hiện có |
| Đổi **filter / tiêu chí lọc** | Record thiếu field; xuyên ngày/tháng; thứ tự sort |
| Đổi **rule nghiệp vụ / quỹ** | Validate MSG; approve/reject; lịch sử; màn hiển thị khác cùng data |
| Đổi **setting ON/OFF** | Data cũ; batch; toggle lại |
| Chỉ **MSG / label** | Copy JP — thường đã chốt slide → ít Q |

**Không** chạy toàn bộ bảng trên mọi ticket — chỉ nhánh **DELTA chạm**.

### 4.3 Ví dụ #272614 — audit đúng vs sai

**DELTA:** thêm 出力単位「1ファイルにまとめる」cho Dayoff Report Excel.

| Điểm quyết định | Từ đâu suy ra | Q |
| --------------- | ------------- | --- |
| Granularity sheet × 所属/休暇グループ | Option gộp file **đụng** multi-row user hiện có | Q1 High |
| ファイル名・シート名 | Output **artifact mới**（1 xlsx nhiều sheet）— rule đặt tên chưa có trong ticket | Q2 High |
| Label / default radio | UI mới — copy Work Report? | Q3 |
| Giữ/reset filter | UI mới trên MH đa loại 帳票 | Q4, Q5 |
| PDF 休暇簿 | **Không thuộc DELTA**（ticket chỉ Excel） | **Không hỏi** |

**Sai lầm agent:** nhảy thẳng checklist / mirror #262274 → hỏi PDF; **không** trace từ DELTA → thiếu ファイル名.

### 4.4 Ví dụ khác — cùng MH, DELTA khác → Q khác

| Ticket | DELTA | Q điển hình（khác #272614） |
| ------ | ----- | --------------------------- |
| #273541 AT0029 CSV | 3 pulldown filter mới | Default từng pulldown; phạm vi cột ngày; sort — **không** hỏi ファイル名 帳票 |
| #273663 setting 失効 | Rule tiêu thụ quỹ | Popup validate; approve; AT0049 hiển thị — **không** hỏi export unit |

---

## 5. Bảng traceability — bắt buộc trong `qa-proposed.md`

Sau draft REQ, ghi section **Decision audit**:

```markdown
## Decision audit

**DELTA ticket:** {1–2 câu}

| REQ# | Bullet / hành vi | Dev tự quyết? | Q# / Đã chốt / Không hỏi |
| ---- | ---------------- | ------------- | ------------------------ |
| 1 | Option 1ファイルにまとめる — số sheet × user | Không | Q1 |
| 1 | Tên file / tên sheet khi gộp | Không | Q2 |
| 1 | Label + default 出力単位 | Không | Q3 |
| 1 | … | Có — copy #262274 slide | Đã chốt — slide HTML |
| — | PDF 休暇簿 | — | Không hỏi — ngoài DELTA Excel |
```

**Cổng ERROR:**

- Mọi dòng「Không」mà **trống Q#** → FAIL
- REQ có「theo Q&A #N」mà **không có Q N** → FAIL
- Q không map về REQ bullet / DELTA → WARNING（orphan — xóa hoặc giải thích）

---

## 6. Quan hệ checklist A～F

| Checklist | Dùng khi |
| --------- | -------- |
| A Design | DELTA có UI/pulldown mới |
| B Filter | DELTA có tiêu chí lọc / export filter |
| C Format cột | DELTA đổi CSV/cột ngày |
| D Phạm vi | Ticket mơ hồ scope BV |
| E Giữ/reset UI | DELTA thêm filter trên MH đa option |
| F 帳票 出力単位 | DELTA đổi cách tạo/tải 帳票 |

**Rule:** checklist **bổ sung** sau audit — nếu audit đã cover, checklist chỉ **xác nhận**; nếu checklist gợi ý Q mà **ngoài DELTA** → **không** thêm（vd. PDF）.

---

## 7. Checklist tự kiểm agent（trước sync）

- [ ] Đã viết **DELTA** 1–3 câu
- [ ] **Decision audit** đủ dòng cho mọi bullet Update **chưa chốt**
- [ ] Mỗi Q map về ≥1 dòng audit
- [ ] Không Q orphan / ngoài phạm vi ticket
- [ ] Checklist A～F chỉ mục **liên quan DELTA** đã rà
- [ ] REQ không meta「theo SRS」; không「theo Q&A #N」thiếu Q

---

## 8. Fail case liên quan

→ [`fail-cases.md`](fail-cases.md) FC-05（PDF orphan）, FC-06（thiếu audit → thiếu Q）.
