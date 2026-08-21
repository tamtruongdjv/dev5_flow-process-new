# Cấu trúc REQ — bao nhiêu hàng, tách theo MH, ticket mới vs có draft

> **Chốt BA (2026-08-03):** Một màn hình **có thể** có nhiều REQ nếu sửa **nhiều cụm độc lập**. **Không** tách cùng một thay đổi thành nhiều REQ lặp nội dung（vd. UI / output / NFR → 3× AT0073）.  
> Ticket **không** phải lúc nào cũng có draft BA trên `1.REQ` — ticket mới gen **100% từ đầu** theo quy trình dưới.

---

## 1. Hai nhánh Mode A Dev（bắt buộc phân biệt）

| Nhánh | Khi nào | Nguồn cấu trúc REQ | Ticket ví dụ |
| ----- | ------- | ------------------ | -------------- |
| **A — Có draft BA** | Tab `1.REQ` đã có hàng với **Description / tiêu đề `AT00xx`** do BA điền trước Mode A | **Bám khung** số REQ + mã MH của BA → refine nội dung từ ticket / SRS / Q&A | #272614（BA đã ghi AT0073 + AT0029） |
| **B — Ticket mới / Sheet trống** | `1.REQ` chỉ template（header, hàng ID trống）— **không** có mô tả REQ | **Gen từ đầu** theo §2–§4 — **không** có bản tham chiếu Released bắt buộc | Ticket feature hoàn toàn mới |

### Nhánh A — Rule

1. Đọc **toàn bộ** hàng REQ hiện có trước khi viết `.md`.
2. **Giữ** số REQ và mã MH trên từng hàng — chỉ bổ sung/sửa **Hiện tại / Update / Priority / Status**.
3. **Không** gộp / tách lại cấu trúc trái BA **trừ khi** BA confirm hoặc impact matrix chứng minh thiếu MH（vd. BA quên AT0029）→ báo chat trước khi thêm hàng.

### Nhánh B — Rule（ticket mới 100%）

1. **Không** mirror nguyên cấu trúc ticket Released khác（#262274, #273541…）nếu phạm vi / MH **khác**.
2. Ticket Released / slide tương tự → chỉ **tham chiếu UI copy / pattern đã làm** — **không** thay impact matrix + SRS.
3. Thiếu SRS màn → `code-investigation.md` + Q&A; **không** bịa chi tiết.

---

## 2. Có đảm bảo 100% REQ đúng theo màn không?

**Không cam kết 100%** cho mọi ticket mới — đặc biệt Profile L, thiếu SRS, domain chưa có trong catalog.

Skill **giảm lỗi hệ thống** và **chuẩn hóa quy trình**; BA review vẫn bắt buộc.

| Đảm bảo được（mọi ticket） | Không cam kết 100% |
| ------------------------- | ------------------ |
| Chạy impact matrix **MH × thao tác** trước khi viết REQ | Mọi edge case nghiệp vụ hiếm chưa từng gặp |
| Mỗi MH impact「Có」→ **có ít nhất 1 REQ** tiêu đề đúng `AT00xx` | Chi tiết MSG/UI chính xác tuyệt đối nếu chưa có SRS và chưa Q&A |
| **Không** lặp cùng nội dung nhiều REQ（§3） | Ticket domain hoàn toàn mới ngoài checklist A～E / F～J |
| Đọc SRS section MH「Có」+ ghi「SRS đã dùng」 | Thay thế hoàn toàn kinh nghiệm BA trên ticket phức tạp |
| Q&A ưu tiên câu nghiệp vụ High trước default UI | Không cần BA sửa sau draft |
| Cổng chất lượng router §4 — ERROR = 0 | |

**Kỳ vọng thực tế:** draft agent **đủ khung đúng MH + không trùng lặp + Q&A cover gap** → BA review **~5–15 phút** chỉnh chi tiết（không soạn lại từ trắng）.

---

## 3. Quy tắc tách REQ（cốt lõi）

### 3.1 Mặc định: theo **màn hình（MH）**

- Impact matrix đánh dấu MH「Có」→ **tối thiểu 1 REQ** với tiêu đề `AT00xx 名称（VN）`.
- Ví dụ ticket 帳票 Dayoff Report + download: **AT0073**（UI + tạo file）+ **AT0029**（tải file）= **2 REQ** — đúng.

### 3.2 Cho phép: **nhiều REQ trên cùng một MH**

Khi màn đó có **≥2 cụm thay đổi độc lập** — Dev/TE có thể implement / test **tương đối tách** được.

| Ví dụ **đúng** | Lý do |
| -------------- | ----- |
| #273541: AT0029 REQ#1 対象月区分, REQ#2 出力単位, REQ#3 日付出力形式 | Ba pulldown / logic export **khác nhau** |
| AT0024: REQ request mới + REQ popup validate riêng（nếu scope ticket tách） | Hai luồng UI/test khác nhau |

**Test nhanh（cả 3 phải đúng）:**

1. **Tiêu đề REQ**（dòng `AT00xx`）có thể **giống nhau** — phân biệt bằng **nội dung Update**（pulldown / vùng UI khác nhau）.
2. Gộp 2 REQ thành 1 → Description **> ~15 bullet** hoặc **2+ chủ đề không liên quan** → nên tách.
3. Hai REQ **không** copy-paste cùng đoạn **Hiện tại / Update** chỉ đổi vài từ.

### 3.3 Cấm: tách **cùng một thay đổi** nhiều lần（lỗi #272614）

| Cách tách **sai** | Vì sao sai |
| ----------------- | ---------- |
| REQ#1 UI radio 出力単位, REQ#2 logic file, REQ#3 hiệu năng 100 sheet — **cùng AT0073** | **Một tính năng** 出力単位 — NFR = **bullet** trong REQ AT0073 |
| 3 hàng cùng tiêu đề AT0073, **Hiện tại/Update gần giống** | Lặp nội dung — gộp 1 REQ |
| Tách REQ riêng「áp dụng toàn BV」| Scope → bullet cuối **Update** mỗi REQ chức năng |

### 3.4 NFR / tối ưu kỹ thuật（ticket JP）

- Mục CellStyle / dispose / cache trong ticket Redmine → **bullet trong REQ MH liên quan**（thường AT0073 backend export）.
- **Không** REQ riêng「hiệu năng」trừ ticket / BA **tách scope Dev** rõ.

### 3.5 Tham chiếu ticket Released（#262274…）

| Được | Không được |
| ---- | ---------- |
| Copy **text JP** cạnh option, **vị trí UI** radio | Copy **số REQ + cách tách** sang ticket **khác MH / khác domain** |
| Ghi Reference Documents link #262274 | Coi Q&A ticket cũ = đủ — vẫn gen Q theo **SRS màn đang sửa** |

---

## 4. Quy trình gen REQ（Nhánh B — ticket mới）

```text
1. Redmine + slide/Figma + Investigation（nếu có）
2. Impact matrix MH × thao tác → danh sách MH「Có」
3. Với mỗi MH「Có」:
   a. Đọc docs/specs/at00xx.md（full UI + nghiệp vụ + output）
   b. Liệt kê **cụm thay đổi** trên màn đó（§3.2 vs §3.3）
   c. 1 cụm → 1 REQ; nhiều cụm độc lập → n REQ cùng tiêu đề AT00xx
4. Sort Priority; đánh lại ID 1,2,3…
5. qa-proposed.md: ma trận +「SRS đã dùng」+ Q&A（High nghiệp vụ trước）
6. Cổng §4: không trùng lặp; mỗi MH「Có」≥1 REQ
```

---

## 5. Checklist tự kiểm tra trước sync（agent）

- [ ] Đã xác định **Nhánh A hay B**（draft BA có Description không?）
- [ ] Mỗi MH「Có」trong impact matrix → **≥1 REQ** đúng mã MH
- [ ] **Không** có 2+ REQ mà **Update** mô tả **cùng một** pulldown / cùng một 出力単位 / cùng một filter
- [ ] NFR ticket JP → bullet, không REQ riêng
- [ ] Ticket Released chỉ dùng cho **UI copy** — không copy cấu trúc REQ blind
- [ ] `qa-proposed.md` có **SRS đã dùng** + Q High nghiệp vụ trước default UI
- [ ] Số hàng Sheet sau sync = số REQ `.md`; hàng thừa đã blank

---

## 6. Liên quan fail cases

| Case | File |
| ---- | ---- |
| Ghi đè draft BA; tách 3× cùng nội dung | [`fail-cases.md`](fail-cases.md) FC-01 |
| SRS skim; Q&A thiếu | FC-02 |
| Ticket mới không mirror blind | §2 Nhánh B + §3.5 |
