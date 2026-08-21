# Impact Analysis — Phân tích ảnh hưởng (Mode A — bắt buộc trước Q&A)

> **Mục tiêu:** Ticket **mới hoàn toàn**（không có Q&A/requirement cũ）vẫn gen Q&A **đủ ảnh hưởng** — không chỉ bám slide/Figma.
>
> Checklist A～E trong [`qa-coverage-checklist.md`](qa-coverage-checklist.md) chủ yếu cover **export / filter / format cột**.  
> File này cover **luồng nghiệp vụ / data / vòng đời** — phần hay bị thiếu khi slide chỉ mô tả 1 màn hoặc 1 setting.

---

## 1. Nguyên tắc cốt lõi

| | |
| - | - |
| **Slide ≠ phạm vi ảnh hưởng** | Slide thường mô tả **điểm vào**（setting, 1 MH）— không liệt kê hết MH/report/batch bị kéo theo |
| **Đổi rule quỹ = đổi chuỗi** | Setting → batch → request → validate → approve → history → report → hiển thị — **mỗi mắt xích** cần Q nếu slide không nói |
| **Cùng data, nhiều màn** | Popup / tab / CSV / report có thể hiển thị **cùng 休暇残** nhưng rule khác nhau → hỏi **từng nơi** |
| **Không có Q&A cũ** | Dùng **ma trận impact** + SRS repo + code — không chờ BA điền sẵn |
| **Một quyết định = một câu Q** | Sau ma trận: mỗi ô **Chưa rõ** → 1 câu `2b` |

---

## 2. Quy trình — 3 phase / 5 bước（trước khi gen REQ / Q&A）

```text
PHASE A — Scope discovery（màn hình "nghi ngờ"）
  ① Xác định "điểm thay đổi"（entity + rule）        → §3
  ② Trace luồng dữ liệu（setting → … → hiển thị）    → §4
  → candidate_screens

PHASE B — Verify & extend bằng code（màn hình "chắc chắn"）
  ③ Lập ma trận MH × thao tác                        → §5
  ④ Đọc SRS repo + code（grep entity / màn liên quan）→ §6 + §2.1
  → confirmed_screens（bỏ màn không đụng, thêm màn bị kéo theo）

PHASE C — Decision audit
  ⑤ Mỗi ô ma trận "Chưa rõ" → Q&A 2b + bullet REQ    → §7, req-qa-traceability.md
```

Ghi tóm tắt ma trận vào `qa-proposed.md` mục **Impact matrix**（BA review nhanh）.

---

## 2.1 Phase B — verify & extend（bắt buộc, kể cả khi BA đã chỉ định màn hình）

Phase A chỉ ra màn hình **được nhắc tới**. Phase B trả lời màn hình nào **thật sự bị đụng**. Hai câu hỏi tách bạch:

| Hướng | Câu hỏi | Rủi ro nếu bỏ |
| ----- | ------- | ------------- |
| **Verify**（thu hẹp） | Màn X trong candidate có thật sự đọc/ghi entity đang đổi không? | REQ thừa cho màn không đụng → Dev estimate sai, Q&A hỏi thừa |
| **Extend**（mở rộng） | Còn màn nào **không ai nhắc** nhưng dùng chung entity / API / bảng đó? | **Thiếu REQ** — lỗi nặng nhất, phát hiện lúc test hoặc sau release |

### Cách chạy Extend

```text
① Từ entity/rule ở §3, grep source lấy điểm ghi dữ liệu
     service-attendance / service-batch  → model, repository, migration đụng bảng đó
② Từ bảng/API đó, grep NGƯỢC ra mọi nơi đọc nó
     web-drjoy → component/page nào gọi endpoint đó
     service-* → job/report/export nào select bảng đó
③ Mỗi nơi đọc → map ra mã màn AT00xx（qua route, i18n key, ja.json）
④ Màn nào chưa có trong candidate → thêm vào ma trận, đánh dấu「phát hiện từ code」
```

Chi tiết lệnh grep và cấu trúc repo: [`code-investigation.md`](code-investigation.md).

### Nguyên tắc

- **BA chỉ định màn hình không thay thế Phase B.** BA nắm nghiệp vụ, không nắm hết dependency code — chỉ định tay thường thiếu màn downstream. Chạy Phase B để verify lời BA, không phải để bỏ qua.
- Màn **loại bỏ** ở bước Verify cũng phải ghi vào `qa-proposed.md` kèm lý do — để BA review được quyết định thu hẹp.
- Màn **thêm** ở bước Extend phải ghi rõ「phát hiện từ code, chưa có trong ticket」— đây thường là nguồn câu hỏi giá trị nhất cho khách.
- Không tìm được điểm ghi/đọc trong code（màn quá cũ, code không rõ）→ ghi「chưa verify được」+ hỏi BA, **không** im lặng coi như không ảnh hưởng.

**Output Phase B** → ghi vào `qa-proposed.md`:

```markdown
## Confirmed screens（Phase B）
| MH | Nguồn | Verify | Ghi chú |
| -- | ----- | ------ | ------- |
| AT0024 | ticket | ✅ có đụng | popup 有効期限 |
| AT0030 | spec「màn liên quan」 | ❌ loại | không đọc entity này |
| AT0107 | **code** | ✅ có đụng | select cùng bảng, ticket không nhắc |
```

---

## 3. Bước ① — Xác định điểm thay đổi

Từ ticket/slide, ghi rõ:

| Trường | Ví dụ #273663 |
| ------ | ------------- |
| **Entity** | 休暇残数 / trạng thái 失効 |
| **Rule mới** | 失効後も有効期限内なら Admin FP12 All được tiêu thụ |
| **Trigger** | AT0027 checkbox ON/OFF |
| **Quyền** | Admin FP12 All（勤務管理(全体)） |
| **Phạm vi thời gian** | 申請対象日 ∈ khoảng hiệu lực gốc |

Nếu không tách được entity → **dừng**, hỏi BA（TH1）— không gen Q mơ hồ.

### 3.1 Chọn flow type（ticket khác #273663）

→ [`flow-type-catalog.md`](flow-type-catalog.md)

| | |
| - | - |
| **Một ticket có thể nhiều type** | VD: setting + request + export → chạy SETTING-FLAG + REQ-APPROVAL + EXPORT-FILTER |
| **Không copy luồng #273663** cho ticket CSV/template/shift | Chọn type theo heuristic §1 catalog |
| **Luôn chạy khung chung** | Ma trận MH×thao tác + grep SRS（catalog §2） |

Ghi type đã chọn vào `qa-proposed.md` mục **Flow types**.

---

## 4. Bước ② — Trace luồng dữ liệu（generic Attendance）

Áp dụng **mọi ticket đụng quỹ nghỉ / request / chấm công**. Bỏ qua nhánh không liên quan; **ghi rõ "Không hỏi" + lý do** trong `qa-proposed.md`.

```mermaid
flowchart LR
  S[Setting AT0027] --> J[Batch Job047]
  S --> R[Tạo request AT0024]
  R --> V[Validate MSG]
  R --> O[Thứ tự tiêu thụ quỹ]
  R --> A[Approve AT0022]
  A --> H[Lịch sử AT0051 / AT0029]
  H --> P[Report AT0073 / CSV]
  R --> D[Hiển thị AT0001 / AT0049 / AT0029]
  A --> U[Reject / 非承認]
```

Với **mỗi nút** trên luồng, hỏi（nếu slide không chốt）:

| Nút | Câu hỏi bắt buộc rà |
| --- | -------------------- |
| **Setting** | Default; ai sửa; ON/OFF ảnh hưởng data cũ; toggle giữa ON→OFF→ON |
| **Batch** | Job có chạy không khi setting ON（vd. Job047）; data đã 失効 trước khi ON |
| **Tạo request** | Màn nào（AT0024B/F, AP9005）; popup 有効期限; validate thiếu quỹ; **代理申請**; multi-day 対象日 |
| **Tiêu thụ quỹ** | Thứ tự khi nhiều loại quỹ（有効 / 未失効 / 失効済）; nhiều quỹ cùng loại（古い順） |
| **Approve** | Confirm popup; bulk approve; thứ tự approve ảnh hưởng request khác; setting OFF sau khi tạo |
| **Reject / 非承認** | Quỹ hoàn về pool nào（有効 vs 失効済）; khác nhau theo loại request |
| **Lịch sử** | Record mới vs sửa record cũ; **備考** text; edit/delete; **record chuyển đổi**（日↔時間） |
| **Hiển thị** | Tab nào đổi / tab nào giữ; **popup vs màn chính** có thể khác rule |
| **Export / report** | Header vs body; ai download được; theo **対象日** hay **setting hiện tại** |

---

## 5. Bước ③ — Ma trận MH × thao tác

Điền **Có ảnh hưởng / Không / Chưa rõ** cho tỗi ô. **Chưa rõ → bắt buộc Q&A.**

### 5.0 Từ ma trận → số REQ（[`req-structure.md`](req-structure.md)）

**Sau khi điền ma trận**, suy ra số hàng REQ **trước** khi viết Description:

| Bước | Rule |
| ---- | ---- |
| 1 | Liệt kê mọi MH có **≥1 ô「Có」** → mỗi MH **tối thiểu 1 REQ** |
| 2 | Trên từng MH「Có」, liệt kê **cụm thay đổi**（pulldown mới / vùng UI / luồng download khác nhau） |
| 3 | 1 cụm độc lập → 1 REQ; **≥2 cụm độc lập** → n REQ **cùng tiêu đề AT00xx**（#273541） |
| 4 | **Cấm** tách cùng cụm theo layer UI / output / NFR（#272614 lỗi 3× AT0073） |
| 5 | **Có draft BA** trên `1.REQ` → **bám khung BA** thay vì tự suy từ bước 2–3（Nhánh A） |

Ghi tóm tắt「MH → số REQ dự kiến」vào `qa-proposed.md` mục **Impact matrix**（vd. `AT0073×1, AT0029×1 = 2 REQ`）.

### 5.1 Cột thao tác（chuẩn）

| Thao tác | Mô tả ngắn |
| -------- | ----------- |
| **View-main** | Layout màn chính（không popup） |
| **View-popup** | Popup 有効期限 / tooltip / modal |
| **Create** | Tạo request / cấp quỹ |
| **Validate** | MSG lỗi / confirm trước submit |
| **Approve** | Duyệt / bulk approve |
| **Reject** | 却下 |
| **Unapprove** | 非承認 / hủy duyệt |
| **History-record** | AT0051 / 休暇履歴 — bản ghi + 備考 |
| **Export** | CSV / download |
| **Report** | AT0073 等 |
| **Batch** | Job047 等 |
| **Mobile** | AP90xx tương ứng |

### 5.2 Hàng màn — seed theo domain（bổ sung khi trace）

**Request 休暇 / 休暇残:**

| MH | Web | Mobile | Ghi chú |
| -- | --- | ------ | ------- |
| Setting | AT0027 | — | |
| Request | AT0024B, AT0024F | AP9005 | F = từ AT0001 |
| Timesheet | AT0000, AT0001 | AP9001 | Nhiều **tab** — tách từng tab |
| 休暇管理 | AT0049 | — | Hay bị bỏ sót |
| 休暇履歴 | AT0051, AT0029 | — | UI + CSV |
| 休暇残数 DL | AT0029 | — | Khác tab 休暇履歴 |
| Approve | AT0022 | AP9007 | |
| Report | AT0073 | — | Header ≠ body |

**Ví dụ #273663 — ô hay thiếu nếu chỉ đọc slide 11:**

| MH | View-main | View-popup | Validate | Approve | Unapprove | History | Export |
| -- | --------- | ---------- | -------- | ------- | --------- | ------- | ------ |
| AT0027 | — | — | — | — | — | — | — |
| AT0024 | — | **C** | **C** | — | — | — | — |
| AT0001 tab 休暇残数 | **K** | **C** | — | — | — | — | — |
| AT0001 tab 有給取得日数 | **C** | — | — | — | — | — | — |
| AT0049 | **C** | — | — | — | — | **C** | — |
| AT0051 | — | — | — | — | — | **C** | — |
| AT0029 DL | — | — | — | — | — | — | **C** |
| AT0073 | **K** | — | — | — | — | **C** | **C** |
| AT0022 | — | — | — | **C** | **C** | — | — |

Chú thích: **C** = có ảnh hưởng cần Q; **K** = giữ / không đổi cần confirm.

---

## 6. Bước ④ — Nguồn điều tra（không cần Q&A cũ）

Thứ tự **bắt buộc** trước khi chốt "Không hỏi":

| # | Nguồn | Việc làm |
| - | ----- | -------- |
| 1 | **Slide / Figma / ticket** | Chỉ coi là **explicit scope** — không coi là đủ |
| 2 | **`docs/specs/at*.md`** | `grep` entity → liệt kê MH **đã GenSpec** |
| 3 | **Source code**（**bắt buộc** nếu màn impact **chưa có** SRS） | → [`code-investigation.md`](code-investigation.md) |
| 4 | **`terminology.md`** | Tên tab/field |
| 5 | **`web-mobile-mapping.md` + Sheet live** | Cặp AP90xx |
| 6 | **Code spot-check**（Profile M/L — luôn） | `web-drjoy` + `service-attendance` + `service-batch` + `ja.json` |
| 7 | **Estimate spreadsheet** | Item con có thể rộng hơn slide ticket con |

### Grep SRS gợi ý（休暇残 / 失効）

```text
docs/specs/ — pattern: 失効|休暇残|消化|Job047|有効期限|備考|非承認|代理申請
```

Ticket #273663: SRS có `at0024.md`, `at0049.md`, `at0051.md` — **phải đọc** trước khi gen Q; nếu đọc sẽ thấy AT0049, AT0051 record type, popup AT0024.

---

## 7. Bước ⑤ — Domain checklist theo flow type

Chọn checklist theo [`flow-type-catalog.md`](flow-type-catalog.md).  
**REQ-APPROVAL / 休暇残** → F～J bên dưới. **EXPORT-FILTER** → [`qa-coverage-checklist.md`](qa-coverage-checklist.md) B,C,E. Có thể chạy **nhiều bộ**.

### F～J — REQ-APPROVAL / 休暇残（khi type áp dụng）

### F. Setting & batch

- [ ] Checkbox / label JP + default + Figma
- [ ] ON: batch（Job047）dừng hay chạy; quỹ đã 失効 **trước** khi ON có dùng được không
- [ ] OFF: quỹ chưa dùng hết; request pending; **đã dùng một phần** rồi OFF
- [ ] Phạm vi toàn BV

### G. Request & tiêu thụ quỹ

- [ ] MH: AT0024B, AT0024F（AT0001）, AP9005
- [ ] **代理申請** vs self-only
- [ ] Popup 有効期限: màn chính vs popup; **申請対象日** single / multi-day
- [ ] Validate MSG: 残日数 / 累計 — có tính quỹ mới không
- [ ] **Thứ tự tiêu thụ** khi nhiều loại quỹ (+ 古い順 nếu nhiều 失効済)
- [ ] Record **時間・分** / chuyển đổi ngày↔giờ trên AT0051（UI 備考, nút ✕）

### H. Approve / reject / 非承認

- [ ] AT0022 + AP9007: confirm popup（MSG JP）
- [ ] Bulk approve: nhiều loại lỗi — hiển thị MSG thế nào
- [ ] Setting OFF **sau** khi tạo request: approve được không
- [ ] **却下（reject）** — có khác thường không
- [ ] **非承認（unapprove）** — quỹ hoàn về pool nào（有効 / 失効済）
- [ ] Thứ tự approve request ảnh hưởng request khác（cùng user / cùng kỳ quỹ）

### I. Hiển thị & báo cáo（tách từng MH / tab）

- [ ] AT0001: **từng tab**（休暇残数 vs 有給取得日数 vs …）— không gom chung
- [ ] AT0049 休暇管理 — cột / record 失効
- [ ] AT0051 / AT0029 休暇履歴 — hiển thị record 失効; 備考; edit/delete
- [ ] AT0029 休暇残数 **download** — ai export; cột nào; 対象日 × setting
- [ ] AT0073: **header** 付与 vs **body** tiêu thụ — có thể khác rule（header không đổi, body có 備考）
- [ ] Nơi nào **giữ nguyên** cần confirm（tránh user thấy lệch popup vs màn）

### J. Mobile

- [ ] Mapping AP9005 / AP9007 / …
- [ ] Estimate Mobile = 0 vẫn **hỏi** có implement cùng Web không

---

## 8. Vì sao #273663 thiếu — map vào checklist

| Nội dung thiếu lúc gen đầu | Checklist đáng lẽ bắt | Nguyên nhân skill cũ |
| --------------------------- | --------------------- | -------------------- |
| AT0049, AT0051 convert 日→時間 | I + grep SRS `at0049`, `at0051` | Không có bước trace; không đọc SRS |
| Thứ tự tiêu thụ / approve order | G + H | Không có ma trận tiêu thụ |
| 非承認 hoàn quỹ 失効済 | H | Không có mục vòng đời unapprove |
| Bulk approve MSG | H | Chỉ hỏi approve đơn |
| AT0073 header **không** đổi | I（tách header/body） | Suy từ slide → sai |
| Tab 有給取得**日数** | I + terminology | Gom nhầm tab; không tra terminology |
| Job047 | F | Không trace batch |
| Setting OFF một phần đã dùng | F | Không hỏi transition state |

**Kết luận:** Không phải thiếu "Q&A cũ" — thiếu **bước impact analysis** trước checklist A～E（export-heavy）.

---

## 9. Output bắt buộc trong `qa-proposed.md`

```markdown
## Impact matrix（tóm tắt）

| MH | ... | Ghi chú |
| -- | --- | ------- |

## Domain checklist
| F Setting | ✅/❌ + Q# |
| G Request | ... |
| H Approve | ... |
| I Display | ... |
| J Mobile | ... |

## Không hỏi
| Chủ đề | Lý do（SRS/slide explicit） |
```

---

## 10. Liên kết checklist khác

| File | Khi nào |
| ---- | ------- |
| [`qa-coverage-checklist.md`](qa-coverage-checklist.md) A～E | **Sau** impact matrix — export/filter/format/UI state |
| [`terminology.md`](terminology.md) | Trước khi ghi tên tab/field vào Q |
| [`web-mobile-mapping.md`](web-mobile-mapping.md) | Cột Mobile ma trận |
| [`requirements-template.md`](requirements-template.md) | Mỗi cụm impact → 1 REQ |

**Thứ tự Mode A:** `impact-analysis-checklist.md`（F～J）→ `qa-coverage-checklist.md`（A～E）→ gen Q&A.
