# Q&A — Checklist độ phủ (Mode A)

> **Chính — ticket-specific:** [`req-qa-traceability.md`](req-qa-traceability.md) — **Decision audit** từ DELTA + REQ.  
> **Phụ — domain pattern:** checklist A～F bên dưới — **chỉ** rà mục liên quan thay đổi ticket; **không** thay Decision audit.

> Mục tiêu: mọi **khoảng trống quyết định** trong REQ đều có Q hoặc「Không hỏi」+ căn cứ — không dựa checklist cố định.
> Sau khi KH trả lời → Mode B update REQ.

---

## 0. Trước A～F — Impact + Decision audit（bắt buộc）

| Bước | File | Nội dung |
| ---- | ---- | -------- |
| Impact | [`impact-analysis-checklist.md`](impact-analysis-checklist.md) | Ma trận MH × thao tác |
| **Decision audit** | [`req-qa-traceability.md`](req-qa-traceability.md) §4–§5 | DELTA → mỗi bullet REQ chưa chốt → Q; bảng traceability trong `qa-proposed.md` |
| Checklist A～F | File này §2 | **Sau** audit — bổ sung pattern domain hay sót |

**Thiếu Decision audit** → hay hỏi thiếu（vd. ファイル名 khi thêm export gộp file）hoặc hỏi thừa（vd. PDF ngoài DELTA）.


## 1. Nguyên tắc

| | |
| - | - |
| **Slide/Figma ≠ đã chốt với KH** | Có trên tài liệu vẫn **hỏi xác nhận** nếu cần OK khách（design package, pulldown, default） |
| **KH chỉ chỉ định một phần** | Slide/ticket liệt kê **ví dụ hoặc một phần** → vẫn **hỏi mở rộng** phần liên quan（cột ngày khác, sort, edge case…）để spec **đồng nhất, toàn vẹn** — **không** chỉ hỏi đúng phạm vi tài liệu |
| **Một câu = một quyết định** | Không gộp nhiều scenario khác nhau vào một câu |
| **Ma trận filter × output** | Mỗi tổ hợp filter / đơn vị output → edge case riêng |
| **Slide liệt kê một phần** | Dùng **kiểu 3**（hỏi trực tiếp）— **không** đề xuất sẵn phạm vi hẹp chỉ vì slide ghi vậy |
| **Câu nội bộ vẫn hỏi** | Subject Redmine lệch slide（vd. AT0060 vs AT0029）→ **vẫn gen Q** dù BA có thể đoán |

---

## 2. Checklist bắt buộc rà（trước khi ghi Investigation）

Đánh dấu mentally từng mục; thiếu → bổ sung câu Q&A.

### A. Xác nhận design / UI mới

- [ ] **Gói design tổng hợp:** link Figma + **toàn bộ** pulldown/checkbox mới + **label JP** + **giá trị default** + liên quan ticket khác（nếu có）→ **1 câu** xin KH 「この内容でよいですか」
- [ ] Subject Redmine / slide / Figma **lệch màn hình** → câu xác nhận màn đích
- [ ] Copy UI / mô tả **lệch option thực tế**（vd. `YYYYMMDD` vs `yyyy/mm/dd`）→ câu chốt copy

### B. Filter / tiêu chí lọc mới

Với **mỗi** tiêu chí lọc mới（vd. 対象月区分 = 増減日 vs 該当日）:

- [ ] Bản ghi **không có** field làm tiêu chí（付与・失効・cấp quỹ）→ ① dùng field thay thế（増減日）② loại khỏi export
- [ ] **Thứ tự sort** file export khi tiêu chí đổi + có mix bản ghi có/không có field（**không** có trên slide vẫn phải hỏi）
- [ ] Request **xuyên ngày**（日跨ぎ）→ bản ghi có vào / ra filter thế nào
- [ ] Request **xuyên tháng** × **từng** 出力単位:
  - [ ] **期間で1行** — phần nào của khoảng được export / bị loại
  - [ ] **1日1行** — tách dòng + giá trị cột（該当日, 増減（日）, cột khác）

### C. Định dạng output（CSV / cột ngày）

- [ ] Slide chỉ liệt kê **một số cột** → hỏi: áp dụng **chỉ các cột đó** hay **mọi cột ngày**（有効期間・失効日…）
- [ ] Có / không kèm **曜日** — xác nhận từng nhóm cột nếu KH có thể muốn khác nhau

### D. Phạm vi ticket

- [ ] Slide có mục **ngoài scope** rõ → ghi `meta.md` / `qa-proposed.md`; **không** hỏi lại trừ khi ticket mơ hồ
- [ ] **Phạm vi facility**（toàn bộ BV vs một cơ sở）→ hỏi nếu ticket không nói rõ

### E. Trạng thái UI / filter trên màn（cần cho Dev — hỏi Q&A nếu ticket thêm filter mới）

Áp dụng khi ticket **thêm filter / pulldown** trên màn đã có **nhiều loại export / tab / option**（vd. AT0029 nhiều loại download）:

- [ ] User đã filter xong, **đổi sang option export / loại dữ liệu khác trong cùng màn** → quay lại option cũ: **giữ** hay **reset** giá trị filter?
- [ ] User đã filter, **rời màn**（màn khác / menu khác）→ quay lại: **giữ** hay **reset** về default?

→ Gen **câu Q&A JP** nếu ticket/slide **không** nói rõ. Sau Mode B: ghi vào **備考** REQ liên quan（hoặc bullet **Update** nếu BA chỉ định）.

### F. 帳票 — đổi 出力単位 / gộp file（AT0073, Work Report, …）

Áp dụng khi ticket thêm hoặc mở rộng **出力単位**（vd. `ユーザーごとに1ファイル` vs `1ファイルにまとめる`）trên MH tạo 帳票:

- [ ] **Rà hiện trạng trước khi gen Q:** đọc `docs/specs/at00xx.md` + **grep code**（`listReportType`, `BusinessReportTypes`, `isExportToExcel`…）— xác định loại 帳票 **đang dùng thật** trong phạm vi ticket; **không** hỏi format đã ngừng / ngoài scope（vd. PDF 休暇簿 khi ticket chỉ 休暇簿（Excel）— xem [`domain-facts.md`](domain-facts.md): PDF chỉ còn là nhánh dự phòng nội bộ, không phải scope nghiệp vụ）
- [ ] User có **nhiều dòng** trên list（所属履歴 / 雇用形態履歴）? output hiện tại **mấy sheet / user**?
- [ ] **休暇グループ / group filter** — chọn `すべて` hoặc nhiều group → ảnh hưởng số sheet / nội dung file thế nào?
- [ ] Option **「1 user = 1 sheet」** / **「1ファイルにまとめる」** → **câu Q&A High, hỏi đầu tiên** về granularity sheet; nêu (A) giữ tách theo履歴/group (B) gộp 1 sheet/user (C) format khác
- [ ] Nếu DELTA tạo **artifact output mới**（1 file nhiều sheet, đổi ZIP↔xlsx…）và REQ **chưa chốt** rule đặt tên → Decision audit phải có dòng **ファイル名 / シート名**（không phải mục checklist cứng cho mọi ticket）
- [ ] **Không** tách nhiều REQ cùng MH chỉ vì UI / output / NFR

→ Ví dụ #272614: DELTA = thêm 出力単位 gộp file → audit suy ra Q granularity + Q tên file/sheet; **không** hỏi PDF（ngoài DELTA）.

---

## 3. Vì sao thiếu Q&A — pattern hay gặp

| Pattern | Triệu chứng | Cách tránh |
| ------- | ----------- | ---------- |
| **Bỏ qua impact analysis（bước 0）** | Thiếu MH liên quan（AT0049）, unapprove, batch, record convert | [`impact-analysis-checklist.md`](impact-analysis-checklist.md) + grep SRS |
| **Coi slide = phạm vi đủ** | Chỉ gen Q cho màn slide nhắc | Ma trận MH × thao tác; slide = 1 hàng |
| **Không đọc SRS repo** | Sai tab name; thiếu popup/validate đã có trong spec | `grep` entity trong `docs/specs/` trước gen Q |
| **Không tách vòng đời request** | Thiếu approve bulk, reject, 非承認, thứ tự tiêu thụ | Checklist **H** trong impact-analysis |
| **Gom nhiều tab / MH** | 有給取得日数 vs 有給取得状況 | Checklist **I** — từng tab; `terminology.md` |
| **Coi slide = đã chốt** | Bỏ qua câu xác nhận design pulldown | Luôn chạy mục **A** |
| **Không rà hiện trạng 帳票** | Hỏi PDF / format đã ngừng; thiếu ファイル名・シート名 | §2.F — grep code + scope ticket |
| **Chỉ đọc slide, không suy export runtime** | Thiếu sort order, thứ tự dòng | Luôn chạy mục **B**（sort + mix record type） |
| **Bỏ qua trạng thái UI filter** | Thiếu giữ/reset filter khi đổi option / rời màn | Luôn chạy mục **E** khi có filter mới trên MH đa option |
| **Gộp scenario** | Chỉ hỏi 1日1行, thiếu 期間で1行 xuyên tháng | Tách câu theo ma trận filter × output |
| **Bám slide phạm vi cột** | Hỏi ngược hướng BA（đề xuất hẹp, KH muốn rộng） | Kiểu **3** — liệt kê cả hai hướng, không giả định slide đủ |

---

## 4. Mâu thuẫn「phạm vi cột ngày」— giải thích

Không phải hai câu trả lời KH mâu thuẫn nhau, mà **hướng câu hỏi Skill vs thực tế BA**:

| | Skill #273541 Q5 | BA #259352 Q5 |
| - | ---------------- | ------------- |
| **Cách hỏi** | Kiểu 1 — **đề xuất sẵn** chỉ 3 cột（bám slide 5） | Kiểu 3 — hỏi có mở rộng **有効期間・失効日** không |
| **Căn cứ** | Slide 5 liệt kê 該当日・申請日・増減日 | BA biết CSV còn cột ngày khác |
| **Kết quả KH** | （chưa hỏi theo hướng Skill） | **すべてに適用** |

**Bài học:** slide liệt kê ví dụ / một phần → **không** dùng kiểu 1 để「chốt hộ」phạm vi hẹp; phải hỏi mở「chỉ các cột slide hay toàn bộ cột ngày」.

---

## 6. Trạng thái filter — ví dụ Q&A（Mode A）

Ticket thêm pulldown filter trên AT0029 休暇履歴 CSV:

`AT0029で休暇履歴以外のダウンロード種別に切り替えたあと、再び休暇履歴に戻った場合、filterの値は保持しますか。別画面からAT0029に戻った場合はdefaultに戻しますか。`

（Mode B: answer → **備考** REQ filter hoặc bullet hành vi UI.）

---

## 5. Sau khi rà checklist

1. **Decision audit** + impact matrix đã điền trong `qa-proposed.md`（[`req-qa-traceability.md`](req-qa-traceability.md) §5）.
2. Mỗi bullet REQ **chưa chốt** → có dòng audit + Q#; mọi Q map về audit — không orphan.
3. Checklist A～F: chỉ mục **liên quan DELTA** đã rà; Q checklist **ngoài DELTA** → không thêm.
4. Ghi Investigation; backup `qa-proposed.md`.
5. Tóm tắt chat: DELTA + số Q + **số điểm audit「Không」đã cover**.
