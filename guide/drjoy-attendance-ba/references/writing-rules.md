# Quy tắc hành văn & chi tiết theo mã

> **Khi đọc:** khi cần tra mã A1/I3…, hành văn, MSG types, Mandatory, HTML table.
> **Do NOT load** nếu đang chỉ làm mockup thuần hoặc chỉ tick checklist đã nắm format.

> **Nhãn: [CHUẨN BẮT BUỘC]** — Nơi giữ **đủ** quy tắc theo mã (A1, I3af4, B/D+…).  
> [`foundation.md`](foundation.md) = skeleton + quy trình + **pointer** sang đây — **không** sửa quy tắc ở foundation rồi quên sửa file này.

Đọc Phần A (`foundation.md`) để nắm cách làm; tra **file này** khi cần quy tắc cụ thể. Checklist giao hàng: [`checklist.md`](checklist.md).

> **Bắt buộc** cho mọi spec Markdown `docs/specs/at00xx.md`.  
> Gồm **14 quy tắc hành văn** + mục con **B/A … B/F** + **B/I** — **áp dụng mọi** màn `AT00xx`.

**BA / Agent:** đọc **foundation** rồi **writing-rules** trước khi viết hoặc cập nhật mọi spec.

---

## 14 quy tắc hành văn bắt buộc

| # | Quy tắc | Cách áp dụng |
| - | -------- | --------------- |
| 1 | Dấu `+` / gạch `-` → **bullet `•`** | Trong Description / liệt kê ý: dùng **`•`**. Ý nhỏ: `&nbsp;&nbsp;•` (HTML). **Cấm** `+` và gạch đầu dòng `-` khi liệt kê ý trong spec |
| 2 | Cột Default: `—` → `-` | Giá trị trống trong cột **Default** dùng `-` (không phải bullet liệt kê ý) |
| 3 | button giữa câu viết thường; **cấm** “nút” | Chỉ **Button** / **Icon** khi đứng đầu Type; giữa câu: **button**, icon — **không** viết “nút” |
| 4 | bật/tắt → on/off; vd → VD | Thuật ngữ thống nhất — xem **B/C** (Thuật ngữ & văn phong) |
| 5 | WF = Workform | **Không** viết Workflow |
| 6 | Spec chỉ Markdown | Không yêu cầu sync Google Docs / Word; không thêm THEO DÕI TÌNH TRẠNG vào file Markdown |
| 7 | Bảng viết tắt: STT hẹp; rà soát từ lặp | Chỉ thêm viết tắt khi từ dài lặp ≥ ~5 lần; dùng từ mục **1.** trở xuống |
| 8 | Văn phong **đầy đủ**, không cộc lốc | Câu đủ chủ ngữ–vị ngữ–bổ ngữ. **Cấm** cụm vắn tắt kiểu “không CSV / không 休暇付与”, “thành công thì toast; lỗi thì error popup”, “Sau thao tác chính” (thiếu chủ ngữ). Viết đủ: **Các thao tác chính**; **thành công thì hiển thị toast message, lỗi thì hiển thị error popup**; nêu rõ **ai được / không được** làm gì |
| 9 | D-B, D-C… tách **bullet `•`** | Không viết câu liền nhau; mỗi ý một dòng `•` (ý nhỏ: `&nbsp;&nbsp;•`) |
| 10 | Validate / popup đủ chi tiết | Có Validate thật → MSG **ngắn** ghi JP+(VN) ngay trong Validate; MSG **dài** → **chỉ dẫn link 1.2.4** (không liệt kê M.1, M.2… trong mô tả). **Không** ghi mơ hồ “MSG lỗi chung…” không JP+(VN)/link. **Không có Validate → bỏ khối Validate** — **cấm** `Validate: N/A` / Validate trống chỉ để đủ form |
| 18 | JP trong câu luôn kèm VN | Mọi tiếng Nhật đứng trong câu (kể cả trong bảng thao tác / §2 / §3): `JP (VN)` — **cấm** JP trần |
| 19 | Luồng 1.1 (Mermaid) | **Không** tạo bảng / bullet **Đường dẫn** riêng. Vẽ **Mermaid** đầy đủ từ `Tab 勤務管理` → menu/setting → MH → **option đang mô tả** (nếu spec theo option). **Không** ghi back / quay MH khác / giữ search trong sơ đồ |
| 20 | Tránh từ Anh / thuật ngữ khó | **Cấm**: inclusive, suffix, **extension** (→ **đuôi file** / **định dạng CSV**), trần số, số bán góc, biến thể (khi gọi MH). Dùng: tính cả ngày bắt đầu và ngày kết thúc; text đơn vị; số ngày/giờ tối đa; số nửa độ rộng; mã MH |
| 11 | Dấu chấm cuối câu; viết hoa cụm độc lập | Cụm ngắn không phải câu đầy đủ: **không** chấm; câu/đoạn hoàn chỉnh: **có** chấm; ký tự đầu ô/dòng/cột Loại·Điều kiện trong 1.2.4: **viết hoa** (VD `Toast message`, `Error popup`) |
| 12 | Mục 3 Ghi chú | **Chỉ** ghi điểm mâu thuẫn / cần xác nhận lại / cân nhắc đổi sau — **không** nhồi nghiệp vụ đã có ở trên. Không có nội dung như vậy → **bỏ hẳn mục 3** (không viết “không có ghi chú”) |
| 13 | Mục đích vs 1.1 trùng | **Mục đích** = tổng quan; **1.1** = sơ đồ Mermaid + **Các thao tác chính** — không lặp đoạn mục đích |
| 14 | Đủ khía cạnh mỗi item | **Mục đích / Hiển thị / Nghiệp vụ** (+ **Validate** chỉ khi có; + **Ảnh hưởng** khi có) — gộp chung, không lặp. **Cấm** ghi `Validate: N/A`. Label chỉ xem: **Chỉ xem, không thể edit** (cấm “Chỉ đọc”) |
| 15 | Mô tả hiển thị MSG / danh sách lỗi | Viết đủ động từ: **hiển thị** toast message / error popup; **hiển thị tối đa N dòng trên MH, phần còn lại hiển thị đầy đủ khi tải file lỗi** — **cấm** “thành công thì toast”, “phần còn lại tải file lỗi” (thiếu “hiển thị”) |
| 16 | Tiêu đề bảng thao tác sau 1.1 | Dùng **Các thao tác chính** — **cấm** “Sau thao tác chính” |
| 17 | Meta-câu trong 1.2.4 | **Không** chèn câu kiểu “MSG ở bảng này được dùng tại item… Item mô tả bắt buộc dẫn về mục này” — chỉ giữ luồng ngắn + bảng; việc dẫn link làm tại item |

---

## B/A. Cấu trúc tài liệu *(mục con Phần B — mã quy tắc A1–A8)*

| # | Quy tắc |
| - | ------- |
| A1 | Mục **3. Ghi chú**: chỉ dùng khi có **mâu thuẫn spec** cần xác nhận, điểm cần chỉnh thêm, hoặc cân nhắc đổi sau. **Không** nhồi nghiệp vụ đã viết ở trên; ưu tiên gộp vào mục liên quan. **Không có** → **không tạo mục 3** (cấm placeholder kiểu “không có câu hỏi mở”) |
| A2 | **Message/Popup tách riêng chỉ khi MSG > ~10** (VD AT0024 / AT0026 / import CSV AT0049). **MSG ≤ ~10** → **bắt buộc** gộp JP+(VN) vào item 1.2.3; **không** tạo mục MSG riêng. Khi có mục MSG: item **link click được** tới đúng `M#`. **Default dài** / **pass-fail job**: chỉ bảng (không prose); chỉ khi cần. **Đánh số `1.2.x` liên tục** sau 1.2.3 — bỏ mục MSG thì Default = 1.2.4, Pass/Fail = 1.2.5 (vd AT0074); có MSG thì MSG = 1.2.4 rồi mới tới các mục sau |
| A3 | **Không** có bảng “nhóm loại đơn — khác cột” riêng — mô tả khác biệt trong từng option / từng item |
| A4 | **Không** có bảng “sau khi lưu” trong 1.1 — ảnh hưởng sau lưu ghi tại item button lưu/gửi |
| A5 | **1.2.1**: chỉ **Quyền truy cập** (+ khả năng theo quyền nếu cần). **Không** tách mục “Giá trị ban đầu” — mọi default ghi ở cột **Default** trong 1.2.3 |
| A6 | **Mục đích** (đầu doc) vs **1.2**: không lặp — xem nhận xét **#13** |
| A7 | Giữa các **heading** (## / ### / ####): cách **một dòng trống** (sync script tự chèn) |
| A8 | **Không** ghi dòng **Đối tượng đọc** — sau **Phân loại** đi thẳng tới **THÔNG TIN VỀ TÀI LIỆU** |
| A9 | **1.2.2**: chỉ mô tả MH / vùng ảnh là gì — **không** ghi “Nguồn: Figma…”, “Nguồn: ảnh BA…” |

---

## B/B. Khái niệm, viết tắt *(mục con Phần B — mã B1–B5)*

| # | Quy tắc |
| - | ------- |
| B1 | Chỉ liệt kê từ **dài, lặp nhiều** trong spec — **không** giải thích nghĩa từ vựng JP hay vai trò |
| B2 | Từ mục **1. Phiên bản Web** trở xuống **bắt buộc** dùng viết tắt đã khai báo |
| B3 | **WF** = **Workform** (雇用形態) — **không** phải Workflow. **WP** = **Work pattern** (勤務パターン). **WTT** = **Working time type** (勤務種類). Không lẫn WF ↔ WP |
| B4 | Rà soát mỗi spec: thêm viết tắt khi từ đủ dài và lặp ≥ ~5 lần (VD: MH, MSG, TQK, BV, LRQ, WP, WTT…) |
| B5 | Bảng viết tắt trong Markdown: giữ gọn, dễ đọc (STT / Từ viết tắt / Mô tả) |

---

## B/C. Thuật ngữ & văn phong *(mục con Phần B — không nhầm Phần C checklist)*

| Từ cũ / tránh | Dùng |
| ------------- | ---- |
| Người quản trị | **Admin** |
| Quản lý toàn cơ sở / quyền Admin chi tiết | **Admin FP12 All** / **FP15 All** / **FP12 Limited** / **FP15 Limited** / **FP18** / **FP16** — xem bảng Admin trong [`terminology.md`](terminology.md) |
| Loại đơn / đơn | **loại request** / **request** (sau mục viết tắt: **LRQ**) |
| Nghề nghiệp | **jobtype** |
| Nút | **Button** hoặc **Icon** (chỉ khi đứng đầu mô tả control; **giữa câu viết thường**: button, icon) |
| Thiết lập | **setting** |
| Bật / tắt | **ON** / **OFF** (không viết “bật” / “tắt”) |
| Mờ | **Disable** |
| Từ chối | **reject** |
| Nhân viên | **User** |
| Cơ sở | **BV** (sau khi khai báo viết tắt) hoặc **bệnh viện** (trước mục viết tắt) |
| Message | **MSG** (sau khi khai báo) |
| vd / ví dụ | **VD** |
| Màn hình | **MH** (sau khi khai báo) |
| Proxy / đại lý | **request hộ** / **代理申請** |
| Mục con (danh sách request) | **lý do tương ứng** (申請項目 / 休暇名 / …) |

| # | Quy tắc văn phong |
| - | ----------------- |
| C1 | Câu **đủ chủ ngữ–vị ngữ**, tránh cụt (xem nhận xét **#8**) |
| C2 | **Cụm không phải câu đầy đủ** (textlabel, gạch ý ngắn): **không** chấm cuối |
| C3 | **Câu / đoạn hoàn chỉnh**: có dấu chấm cuối |
| C4 | Ký tự **đầu tiên** mỗi ô / mỗi dòng bullet: **viết hoa** |

---

## B/D. Bảng item (1.2.3) *(mục con Phần B — không nhầm Phần D)*

| # | Quy tắc |
| - | ------- |
| D1 | **HTML** 7 cột; **một bảng duy nhất** cho toàn MH (vùng A/B/C… gộp bằng `colspan="7"`) — **cấm** pipe-table; **cấm** tách nhiều `<table>` theo từng vùng A/B/C/D (xem I3ag, B/D+) |
| D2 | **Type** bắt buộc: Button, Textbox, ComboBox, RadioButton, Checkbox, Label, Icon, Confirm popup, Table, Switch, … — **cấm** `Nhóm control`. Nhiều control cùng item → liệt kê Type cách `/` (vd `ComboBox / Textbox / Table`) |
| D3 | Cột **Default** trên Doc: dùng `-` (không dùng em dash `—`) |
| D4 | Cột **Mandatory** trên Doc: đủ rộng hiển thị một dòng chữ "Mandatory" |
| D5 | Mỗi item đủ **Mục đích / Hiển thị / Nghiệp vụ** (+ **Validate chỉ khi có rule/MSG thật** — **cấm** `Validate: N/A`; + **Ảnh hưởng** khi có) — gộp chung, không lặp |
| D6 | Validate: mô tả **đầy đủ** — VD nhập quá N ký tự → không cho nhập thêm hoặc MSG lỗi **vị trí** + **nội dung JP** |
| D7 | Confirm popup: mô tả **Click OK** làm gì · **Click Cancel** làm gì |

---

## B/E. Chia ý trong Description *(mục con Phần B)*

| # | Quy tắc |
| - | ------- |
| E1 | Ý lớn trong Description: **bullet `•`** — **cấm** `+` và gạch đầu dòng `-` khi liệt kê ý |
| E2 | Ý nhỏ thuộc ý lớn: **`&nbsp;&nbsp;•`** (HTML trong bảng item) hoặc thụt rõ dưới bullet cha |
| E3 | Các đoạn D-B, D-C, tóm tắt option: **không** viết câu liền — tách bằng bullet `•` |
| E4 | Giữ bullet `•` / thụt ý nhỏ khi chỉnh sửa — không đổi lại thành `+` hay gạch `-` liệt kê |

---

## B/F. Bảng Hộp thoại / MSG *(mục con Phần B — **khác** Phụ lục F)*

| # | Quy tắc |
| - | ------- |
| F1 | Bảng MSG/Popup (1.2.4 hoặc mục H): ưu tiên cột theo I3af4 — **không** Mandatory/Default |
| F2 | **Loại (chuẩn Attendance — viết hoa chữ cái đầu trong bảng 1.2.4):** **Inline message** · **Confirm popup** · **Error popup** · **Toast message**. (Word/Doc cũ từng ghi Confirm message / Error message — map sang 4 loại trên khi viết Markdown) |
| F3 | Popup hiển thị **cùng lúc** → **một dòng**; mô tả từng phần trong Description |
| F4 | MSG JP **nguyên văn** từ `ja.json` + `(VN ngắn)` — **copy nguyên văn**, không paraphrase tiếng Nhật. **Nguồn:** tra `ja.json` key `AT00xx.*` |
| F5 | Mọi **hộp thoại**, **thông báo xác nhận**, **message validate/lỗi/cảnh báo** hiển thị cho user phải ghi **nguyên văn tiếng Nhật** đúng như trên màn hình |
| F6 | Cách ghi theo loại: Popup xác nhận → tiêu đề + nội dung JP; button (OK / キャンセル / …) nếu có. Toast / banner → câu JP hiển thị. Validate tại item → trong **Description** (khối Validate) hoặc bảng **1.2.4**: câu JP + `(VN ngắn)`. Nhiều message cùng nhóm → bảng riêng (mục H hoặc cuối vùng D) |
| F7 | Message nhiều dòng / có `<br>`: giữ xuống dòng hoặc ghi đủ từng dòng JP |
| F8 | **Quy tắc hành văn MSG / mô tả (bắt buộc — mọi MH):** (1) **Không** chèn khối hướng dẫn “Cách ghi bảng MSG” vào file spec. (2) **Không** chèn meta-câu kiểu “MSG ở bảng này được dùng tại item… bắt buộc dẫn về mục này” vào đầu 1.2.4 — chỉ luồng ngắn + bảng. (3) **Cột Điều kiện:** chủ yếu **tiếng Việt** dễ hiểu; JP trong điều kiện vẫn kèm `(VN)`. (4) **Cột Message / mọi JP trong Description / 1.1 / §2 / §3:** `JP (VN ngắn)` — **cấm** JP trần (trừ cột Item khi đã có Item name). (5) Validate trống: **「… bắt buộc nhập nhưng lại để trống」**. (6) Validate item: MSG **ngắn** → ghi JP+(VN) tại chỗ **hoặc** link `M#`; MSG **dài** / nhiều case → **chỉ link 1.2.4** (+ `M#` nếu có), **không** liệt kê từng M.x dài trong Description. Link **bắt buộc click được** — **cấm** “xem 1.2.4” trần. (7) **Cấm** “MSG lỗi chung của hệ thống” không kèm JP+(VN)/link. (8) Viết đủ: **hiển thị toast message** / **hiển thị error popup**; **hiển thị tối đa N dòng… phần còn lại hiển thị đầy đủ khi tải file lỗi**. (9) Mỗi hàng MSG trong 1.2.4 nên có `<a id="…-mN"></a>` để item link tới đúng dòng |
| F9 | Cột **Loại** / cụm độc lập trong **1.2.4**: viết hoa chữ cái đầu (`Toast message`, `Error popup`, `Confirm popup`, `Inline message`) — **cấm** viết thường toàn bộ |

**Format gợi ý — bảng message (khi tách bảng MSG / mục H):**

| # | Tình huống hiển thị | Message (JP) | Ý nghĩa |
| - | ------------------- | ------------ | ------- |
| H.1 | Bấm gửi đơn — xác nhận | 申請しますか︖ | Hỏi xác nhận trước khi gửi |

> Khi dùng bảng **1.2.4** chuẩn Attendance: ưu tiên cột theo **I3af4** (Loại / Điều kiện / Message…). Bảng gợi ý trên dùng khi cần bảng MSG ngắn kiểu mục H.

---

## B/D+. Mô tả chi tiết toàn bộ item & nhiều option *(nguồn sự thật — foundation chỉ pointer)*

**Bắt buộc** mô tả **cụ thể và đầy đủ** mọi item trên màn hình, theo thứ tự **từ trên xuống dưới, từ trái sang phải** — không bỏ sót control user nhìn thấy (button, ô nhập, danh sách chọn, textlabel, bảng, hộp tick, …).

| Quy tắc | Yêu cầu |
| ------- | ------- |
| Thứ tự | Trùng thứ tự hiển thị trên UI; chia vùng A, B, C… theo khối giao diện |
| Mỗi item một dòng | Một dòng bảng cho mỗi item (hoặc mỗi cột bảng nếu bảng là trung tâm) |
| Đủ cột thông tin | HTML 7 cột: `# \| Tên trên màn hình \| Ý nghĩa \| Type \| Bắt buộc \| Default \| Description` (trong Description: Mục đích / Hiển thị / Nghiệp vụ / Validate) — chi tiết mã cột: **B/D**, **I3ag** |
| **Một bảng duy nhất** | Toàn bộ vùng A/B/C/D (và option nếu gộp được) nằm trong **một** `<table>` HTML; tiêu đề nhóm = `colspan="7"`. **Cấm** tách nhiều bảng theo vùng A rồi B rồi C…; **cấm** đoạn prose / tóm tắt trước hoặc ngoài bảng (mọi mô tả nằm trong cell Description) |
| Không gộp chung chung | Không viết “các ô tương tự” mà không liệt kê — trừ quy tắc **nhiều option** bên dưới |

Vùng phức tạp: **không** viết tóm tắt ngoài bảng; ghi rule chung vào item header/title (A.0) hoặc Description của item liên quan trong bảng.

### Màn hình có nhiều option (chế độ / loại đơn / tab / …)

Mô tả **lần lượt từng option một**, không gom tất cả vào một đoạn chung.

**Trường hợp các option có nhiều điểm chung:**

1. **(a)** Gộp phần **điểm chung** — mô tả rõ **một lần** ở đầu (item dùng chung cho mọi option: cột chọn, ghi chú, button gửi, …).
2. **(b)** **Option đầu tiên** — mô tả **đầy đủ** mọi item riêng của option đó.
3. **Các option sau** — tiêu đề nhóm ghi **「{Tên option} — tương tự {Option đầu}; các điểm khác biệt sẽ mô tả chi tiết tại từng item」**. **Không** viết “khác biệt bên dưới”. Phần khác biệt viết **trong Description của từng item** (không gom chung dưới tiêu đề nhóm). (Mã liên quan: **I3k**, **I3k2**, **I3t**)

**Trường hợp các option không có điểm chung đáng kể:** mỗi option một subsection riêng (vd. `##### D1. 休暇`, `##### D2. 当直`), mỗi subsection **một bảng HTML** đầy đủ. Khi có điểm chung → **ưu tiên một bảng duy nhất** cho cả MH (nhóm bằng `colspan="7"`), không tách bảng theo vùng A/B/C.

---


## B/I. Quy tắc bổ sung (áp dụng mọi spec AT00xx) *(mục con Phần B — mã I1, I3a…)*

> Agent **bắt buộc** áp dụng khi viết/cập nhật **mọi** `docs/specs/at00xx.md`. Các VD gắn mã MH chỉ để minh họa — **không** yêu cầu MH mới phải giống MH trong ví dụ.

### I.1 Luồng màn hình & quyền truy cập

| # | Quy tắc |
| - | ------- |
| I1 | **1.1 Luồng màn hình:** chỉ **Mermaid** — bắt đầu từ `Tab 勤務管理`, nối đủ menu → MH → option spec (nếu có). **Không** bảng/bullet **Đường dẫn** song song. **Không** ghi back / quay MH khác / giữ search trong sơ đồ |
| I2 | **Quyền truy cập** (1.2.1): tách rõ từng điều kiện — VD **AM0003** ON **勤怠機能**; **RE0031** **FP12_All** — **không** gọi RE là “Admin xanh” |
| I3 | **Không** có section riêng “Logic nghiệp vụ bổ sung” — gộp ảnh hưởng chéo MH/setting vào **Nghiệp vụ** / **Ảnh hưởng** của item liên quan |
| I3a | Tab / menu: ghi **tên tab JP** — **không** gắn mã MH shell thừa khi không cần; khi cần chỉ rõ nguồn vào thì ghi đủ mã MH + tên JP (VD: `AT0001 打刻｜出勤簿`) |
| I3b | Mermaid / luồng: **không** dùng node trung gian kiểu “Điểm vào”; mỗi nhánh đi thẳng từ nguồn vào MH đích |
| I3c | Chỉ ghi mã MH / đường vào **đã verify** đúng ngữ cảnh. MH biến thể / vào từ MH khác: mô tả đủ nguồn + thao tác. Control **chỉ** để chuyển MH (không thuộc form đang mô tả) → ghi ở **1.1**, **không** đưa vào bảng item 1.2.3. (Ví dụ → **Phụ lục F** [CHỈ THAM KHẢO]) |
| I3d | Quyền / giới hạn theo jobtype: ghi **đúng MH + popup/setting đã verify** — **không** nhầm sang MH setting khác cùng domain. (Ví dụ domain request → **Phụ lục F** [CHỈ THAM KHẢO]) |
| I3e | **Proxy** trong Attendance = quyền **request hộ** / **代理申請** — diễn đạt rõ “tạo request hộ User khác”, không để “proxy” / “cross-department” / “route” kiểu dev |
| I3f | Danh sách chọn loại request: viết **request type và các lý do tương ứng** — **không** viết “mục con” / “mục request” |
| I3g | **Mục đích**: **không** ghi “sau khi gửi vào luồng duyệt (AT0022)” — luồng duyệt chỉ nêu khi MH đang mô tả là MH duyệt |
| I3h | Thuật ngữ trạng thái: dùng **ON** / **OFF** — **không** dùng “bật” / “tắt” |
| I3i | **In đậm** để nổi bật: tiêu đề khía cạnh (`Mục đích` / `Hiển thị` / …); quyền / OFF·ON / ngưỡng số; tên MH·button·option quan trọng; điều kiện then/else then. **Không** bôi đậm cả câu dài hoặc mọi label JP |
| I3j | Trong Description: mỗi khối **Mục đích / Hiển thị / Nghiệp vụ / Validate / Ảnh hưởng** phải **tách nhau một dòng trống** (`<br><br>` trên HTML) |
| I3k | Dòng tiêu đề nhóm trong bảng item: **merge 7 cột vào 1 ô** (`colspan="7"`) — VD `Phần chung (áp dụng mọi request type)`; **không** ghi cụm thừa “trừ khi ghi khác biệt”. Option sau: `— tương tự …; các điểm khác biệt sẽ mô tả chi tiết tại từng item` — **không** viết “khác biệt bên dưới” |
| I3k2 | Khi item “tương tự” option/mục khác: phần lệch mô tả ngay trong Description của item đó (cụm: **Các điểm khác biệt sẽ mô tả chi tiết tại từng item** hoặc gộp vào Hiển thị/Nghiệp vụ) — không để khối khác biệt “bên dưới” tiêu đề nhóm |
| I3k3 | Thuật ngữ quỹ nghỉ / hiệu lực: dùng **tiêu thụ** — **không** dùng “bao phủ” khi nói quỹ áp dụng cho ngày nghỉ đang chọn |
| I3aa | Cột **Mandatory**: chỉ **Yes** / **No** / **N/A** — **không** `Conditional`. Không luôn bắt buộc → **No** (+ điều kiện trong Description); không xác định → **N/A** |
| I3ab | Động từ UI: **hiển thị** (không “Hiện”, “chỉ hiện”) |
| I3ac | 休日出勤: **đi làm ngày nghỉ**; ưu tiên **đi làm** thay “làm việc” khi nói hành động User. 休暇取得日 = **ngày nghỉ** (**cấm** “ngày nghỉ bù”, **cấm** “ngày lấy”). 振替休日 = **nghỉ thay thế**; 代休 = **nghỉ bù** (loại nghỉ) |
| I3ad | Điều kiện hiện / bắt buộc của field phụ thuộc setting: liệt kê **đủ MH + cờ setting đã verify** — **không** gom mơ hồ thành “theo setting MH khác” khi code không đọc MH đó |
| I3ae | Nguồn nội dung động (label, mô tả…): nêu **trường + MH setting nguồn**; nêu hành vi khi trống |
| I3af | Message/Popup: **gộp vào item** liên quan (ưu tiên button 申請). Chỉ tách bảng MSG riêng khi quá dài — bảng đó phải **đủ mọi** MSG/Popup |
| I3af2 | **Button 申請 / 保存:** đối chiếu code + `ja.json`. **Ưu tiên** ghi đủ MSG trong Description item. Chỉ tách **1.2.4** khi số MSG **> ~10** (thường nhiều option × hàng chục MSG) khiến 1.2.3 bị dài khó đọc — khi đó item **chỉ refer** bảng. **Cấm** tạo 1.2.4 khi ≤ ~10 MSG (vài toast/confirm/empty/badge) |
| I3af3 | Trước khi hoàn thành: `Grep` spec với pattern `Không thỏa(?! mãn)|đồng thời thỏa(?! mãn)|(?<!thỏa )thỏa(?! mãn)|bao phủ|Conditional|ngày lấy|nghỉ giải lao|Cách ghi bảng MSG|bắt buộc mà trống|Khóa tháng|hình thức lao động|ngày nghỉ bù|\bnút\b|\bstaff\b|account khóa|mất hiệu lực|Chỉ đọc` — phải **0** hit (trừ chú thích cấm trong file này) |
| I3af4 | **1.2.4 Message/Popup:** (1) Bỏ “Nguồn” kỹ thuật; giữ **luồng** ngắn — **cấm** chèn khối hướng dẫn “Cách ghi bảng MSG” vào spec. (2) Cột Loại: **inline message** / **confirm popup** / **error popup** / **toast message**. (3) **Một bảng HTML / nhóm option**. (4) Trong `<td>` dùng `<br>` — **cấm** newline thô. (5) Cột **Điều kiện**: tiếng Việt dễ hiểu — **cấm** mã lỗi E0xx / tên hàm API / chèn nhiều JP khó hiểu. (6) Cột **Message** và mọi JP trong Description: `JP (VN ngắn)`. (7) Validate trống: **「… bắt buộc nhập nhưng lại để trống」**. (8) Cột cuối cố định **Trạng thái tiếp theo** — **cấm** “Hành vi tiếp”. Viết rõ: **Giữ nguyên MH; không cập nhật dữ liệu** (không viết mơ hồ “Không hoàn tất thao tác”); hoặc **Giữ / rời MH tùy loại lỗi**. (9) Tiêu đề→anchor→Luồng **không** dòng trống thừa |
| I3ag2 | Tiêu đề mục cố định **`#### 1.2.3 Mô tả chi tiết`** — **cấm** “Chi tiết từng phần”. **Cấm** prose / bullet **ngoài** bảng HTML; mọi item (kể cả マニュアル) phải nằm **trong** bảng 1.2.3. 1.2.1 dùng **Quyền trên MH** — **cấm** “Khả năng trên MH”. Gọi AT0026 = **申請種類** (+ Option đang dùng); **cấm** nhắc option/phần không liên quan MH. 休暇状況 = **Tình trạng nghỉ** |
| I3ag3 | **`#### 1.2.1 Điều kiện ban đầu`** và **`## 2. Liên quan…`**: bắt buộc **HTML table** — **cấm** bullet `•` / đoạn văn liệt kê. 1.2.1: `<table>` cột `#` / `Hạng mục` / `Mô tả`; nhóm **Quyền truy cập** / **Quyền trên MH** = hàng `colspan="3"`. §2: cột `MH / setting` / `Quan hệ` |
| I3af5 | Mockup 1.2.2: mỗi khối = **đúng 2 hàng** (hàng ảnh + hàng mô tả). **Cấm** hàng header trống `| | |` trước `|:----:|` (sẽ hiện hàng thừa trên preview) |
| I3ag | Bảng 1.2.3 dùng **một HTML table** duy nhất (`colspan="7"`, `<br><br>`); **cấm** Markdown pipe-table; **cấm** tách nhiều bảng theo vùng A/B/C/D. **Cấm Format Document** trên `docs/specs/at*.md` (sẽ phá colspan). Có `.prettierignore`. Buffer lệch → Reload from Disk; giữ bản backup HTML của MH đang sửa nếu cần |
| I3ag4 | **Hiển thị lưới trong Markdown Preview (bắt buộc):** mọi `<table>` spec (1.2.1 / 1.2.3 / 1.2.4 / §2) phải có `border="1" cellpadding="6" cellspacing="0" style="border-collapse: collapse; width: 100%;"` + `<colgroup>` tỷ lệ cột. **Không** bỏ border — nếu thiếu, Preview Cursor/VS Code hiện như văn bản dọc dù data vẫn trong `<td>`. Bảng 1.2.3 thêm `table-layout: fixed` |
| I3ag5 | **Không nhầm «Description trong ô bảng» với «prose ngoài bảng»:** cột Description **được phép** (và bắt buộc) dùng bullet `•` + khối **Mục đích / Hiển thị / Nghiệp vụ / Validate** — miễn là nằm **trong** `<td>` của bảng 7 cột. **Cấm** ghi item / điều kiện / MSG dưới dạng đoạn văn **ngoài** `<table>` |
| I3ag6 | **Cấm dòng trống trong `<table>`** (kể cả giữa `</tr>` và `<tr>` tiêu đề Option). CommonMark / Markdown Preview **cắt khối HTML tại dòng trống** → chỉ vài dòng đầu còn là bảng, phần sau hiện như văn bản dọc. Script: `scripts/fix_html_table_blank_lines.py` |
| I3ah | **Lần sửa đổi** luôn ghi **1.1** khi GenSpec hoặc cập nhật spec (deep update, sửa hành văn, review…). **Cấm** agent tự tăng Ver (1.2, 1.3…). **Chỉ** BA chỉ định tăng Ver khi merge thay đổi từ **ticket mới** vào file spec |
| I3l | Mọi popup / MSG / label JP trong mô tả **kèm tiếng Việt ngắn** ngay sau (format: `JP (VN)`). JP dài → VN tóm tắt ý chính. **Cấm** JP trần trong Mục đích / Hiển thị / Nghiệp vụ / Validate / Điều kiện |
| I3m | Thuật ngữ nghiệp vụ thống nhất: **lý do request** (không “mục request”); **category của lý do request**; **hiệu lực** (không “hạn sử dụng” khi nói 有効期限 quỹ nghỉ); **textlabel** (không “nhãn” / “nhãn phụ”); **đường vào MH** (không “route”) |
| I3n | Default category / mục đầu danh sách: ghi rõ **nguồn master** và quy tắc chọn — thường **mặc định = phần tử đầu theo thứ tự hiển thị**; category không tên → label **未指定** (nếu UI vậy). **Không** viết “ưu tiên 未指定” trừ khi code thực sự tìm 未指定 trước |
| I3o | Tham chiếu setting chéo MH: ghi đủ **vị trí menu/tab + tên JP + (VN ngắn)**. (Ví dụ interval → **Phụ lục F** [CHỈ THAM KHẢO]) |
| I3p | **1.2.1**: **không** viết “User đã đăng nhập Dr.JOY” (mặc định); chỉ điều kiện nghiệp vụ (ON chức năng, quyền, …) |
| I3p2 | **Ngôn ngữ đọc được — User không biết tech (bắt buộc):** **Cấm** đưa mã enum / constant / tên biến code vào spec (`BY_REQUEST`, `FREE`, `NOT_ALLOWED`, `CheckingLogEditingMethod`, tên hàm, path API…). Luôn dịch theo **label UI** (`ja.json`) + **mô tả nghiệp vụ** User hiểu được. **Không** viết “set = BY_REQUEST” — phải ghi setting nào, trên MH nào, ý nghĩa gì. Bảng map thường gặp: xem [`terminology.md`](terminology.md) mục «Mã code → cách ghi spec» |
| I3q | **1.2.1**: chỉ quyền / điều kiện vào MH — **không** nhét MSG lỗi đã mô tả ở 1.2.3 |
| I3r | Mermaid luồng: đi thẳng cột chọn → Button gửi; **không** chèn node form trung gian kiểu “bảng 対象日 + …” trừ khi đó là điểm phân nhánh bắt buộc |
| I3s | Khi nghi default category “ưu tiên 未指定”: **verify code** — thường chỉ lấy `[0]` theo displayOrder; sửa spec theo kết quả verify |
| I3t | Phần chung **không** lặp chi tiết sẽ viết ở từng option (VD popup hiệu lực quỹ nghỉ chỉ ở Option 休暇; bắt buộc comment/file/đơn vị nghỉ mô tả tại option hoặc tại item comment/file tương ứng) |
| I3u | Khi mô tả điều kiện hiện control: liệt kê **đủ mọi điều kiện AND** đã verify từ code — không bỏ sót nửa điều kiện. **Không** chép tên biến code vào spec; diễn đạt bằng tên setting / hành vi UI |
| I3v | Giới hạn số dòng / ngày: ghi rõ hành vi khi đạt max (thường **ẩn** hoặc **Disable** button thêm) |
| I3w | Default ngày: **ngày hiện tại**; nếu vào từ MH lịch/sổ khác thì lấy **ngày đối tượng đã chọn** — không viết mơ hồ “ngày từ lịch” |
| I3x | Thuật ngữ thống nhất (xem SKILL bảng Attendance): **dải ngày**; **ngày working (có plan inside)** (= Daytype có plan — **không** rút thành “ngày working” trần); ngày đếm theo **Check-in** → **ngày đi làm** (**cấm** gọi “ngày working”); **giờ plan inside**; **chốt chấm công**; **workform**; **chấm công**; **research**; **ngày nghỉ**; **request đi làm ngày nghỉ**; **request nghỉ**; **break time**; **tỷ lệ đi làm** (出勤率 — **cấm** “tỷ lệ chuyên cần”); validate trống = **bắt buộc nhập nhưng lại để trống** |
| I3y | Chỉ mô tả control **có trên UI common của BV thường**; bỏ item chỉ cho case đặc thù không thuộc phạm vi spec (VD 時季変更 SEIIKU nếu không đưa vào common) |
| I3z | Style từng option: mỗi item đủ **Hiển thị / Nghiệp vụ** (+ **Validate chỉ khi có**) theo thao tác thực tế; vẫn giữ khung Mục đích |

### I.2 Mockup (1.2.2)

Tiêu đề section cố định: **`#### 1.2.2 Mockup`** (không dùng “Hình ảnh minh họa”). Có thể gắn ảnh từ Doc/Figma/ảnh BA → `docs/specs/assets/{screen-id}/`. **Không** ghi trong spec nguồn ảnh / Google Docs / comment.

| # | Quy tắc |
| - | ------- |
| I4 | Ảnh đặt tại `docs/specs/assets/{screen-id}/` — đặt tên `AT00xx_01.png`, hậu tố vùng/option nếu cần |
| I5 | Nhóm mockup theo vùng UI: **header/filter → bảng theo option → popup/dialog** |
| I6 | Biến thể cùng chức năng: hậu tố `_05a` / `_05b` (VD popup 説明 đầy đủ vs rút gọn) |
| I7 | Chỉ mockup item **thực sự có trên màn hình** — bỏ dòng spec cho control không tồn tại |
| I7a | Mỗi khối ảnh Markdown: **2 hàng** — (1) ảnh `![...](...)` (2) mô tả mã ảnh. **Không** thêm hàng `| | |` trống phía trên (preview sẽ thừa 1 hàng) |
| I7b | **Nguồn ảnh mockup** — xem **Phần D §2**. Figma / ảnh thủ công / cả hai; có **fallback** khi MCP lỗi (D §2.2). Kết quả: ảnh gắn đúng chỗ trong 1.2.2 |

### I.3 Mục đích & cấu trúc nội dung

| # | Quy tắc |
| - | ------- |
| I8 | **Mục đích** ngắn (1–3 câu): setting theo tham số chính → ảnh hưởng nghiệp vụ tổng quát (request/approve, cấp quỹ, export, …) — **không** lặp chi tiết 1.2 |
| I9 | **Không** lặp giá trị cột **Default** trong Description — ngoại lệ: nêu hành vi master/ngoại lệ **một lần** tại item đại diện (VD nhóm checkbox cùng quy tắc) |
| I10 | Gộp control liên quan **một dòng bảng** khi cùng mục đích (VD **‹ / ›** Back/Next tháng — không tách hai dòng) |

### I.4 Tháng / lưu setting (màn thiết lập theo tháng)

| # | Quy tắc |
| - | ------- |
| I11 | Tháng sớm nhất có thể chọn: diễn đạt **ngôn ngữ nghiệp vụ** — “tháng sớm nhất đã có dữ liệu setting liên tục”; **không** ghi tên biến code (`minValidMonth`, …) |
| I12 | **保存** thường áp dụng cho **tháng đang chọn + mọi tháng tương lai**; tháng quá khứ không đổi — ghi tại item **保存**, không tách mục 1.2.4 |
| I13 | Import CSV / copy tháng: ghi rõ **phạm vi tháng đích** bằng từ **tháng đích** (không “target month”, …) |
| I14 | Label tháng đang xem: mục đích là cho Admin thấy **tháng đối tượng** đang setting |

### I.5 Popup & thao tác

| # | Quy tắc |
| - | ------- |
| I15 | Popup con (VD 説明, 利用制限): **chỉ lưu trong popup** khi bấm OK — **không** lưu thay đổi ngoài bảng chính cho đến khi bấm **保存** |
| I16 | Đổi jobtype khi còn chỉnh sửa chưa lưu: popup xác nhận chuyển trang / bỏ thay đổi |

### I.6 Thuật ngữ & văn phong bổ sung

| # | Quy tắc |
| - | ------- |
| I17 | Dùng **jobtype** (không “job type”, “nghề nghiệp”) |
| I18 | **đồng thời thỏa mãn** / **không thỏa mãn** / **thỏa mãn điều kiện** — **cấm tuyệt đối** “thỏa” đứng một mình (“đồng thời thỏa”, “không thỏa”, “thỏa điều kiện”) |
| I19 | **Button** / **button** — **cấm** “nút”. **User** / **user** — **cấm** “staff” khi nói người dùng hệ thống. **Account lock** — **cấm** “account khóa”. **Thu hồi** — **cấm** “mất hiệu lực”/“hết hiệu lực” khi nói 失効日数 / hết hạn quỹ. **Lịch sử nghỉ** — **cấm** “Lịch sử quỹ nghỉ”. **Tên lý do nghỉ master** cho 休暇名 (MH quỹ) — **cấm** gọi mơ hồ “loại nghỉ” khi nghĩa là master. **Bản ghi cấp quỹ** — **cấm** “bản ghi cấp” (thiếu “quỹ”). **Phòng ban của user** — **cấm** “所属 của user” |
| I20 | Label chỉ xem: **Chỉ xem, không thể edit** — **cấm** “Chỉ đọc” / “Nghiệp vụ:• Chỉ đọc” |
| I21 | Không có Validate thật → **bỏ** khối Validate (**cấm** `Validate: N/A` / Validate trống). MSG **ngắn** → JP+(VN) trong Validate hoặc Hiển thị/Nghiệp vụ; MSG **dài** → **chỉ link 1.2.4** (**cấm** liệt kê M.1…M.n). **Cấm** “MSG lỗi chung…” không link. Viết đủ **hiển thị** toast message / error popup |
| I22 | **1.2.1** không liệt kê bảng Giá trị ban đầu; default → cột **Default**. **1.2.2** không ghi nguồn Figma/ảnh |
| I23 | **tại setting đó** (không “đã setting tại cùng chỗ đó”) |
| I24 | **Không** dùng thuật ngữ dev trong spec: ID container DOM, “Không ghi DB”, “series”, tên field/API. **Cấm** `dirty` / `form dirty` — viết **có thay đổi chưa lưu** / **đang chỉnh sửa nhưng chưa lưu**. **Cấm** `dual-list` / `panel` (UI chọn member) — viết **hai danh sách chọn member** (**danh sách bên trái**: chưa chọn; **danh sách bên phải**: đã chọn). Popup/ô chọn khác (tháng, phạm vi CSV…): dùng **popup chọn…** / **ô chọn…** — **cấm** `panel` |
| I25 | Danh sách option dài: **bullet `•`** + ý nhỏ **`&nbsp;&nbsp;•`** — **không** nối bằng dấu `/`; **cấm** dùng `-` / `+` làm đầu dòng liệt kê trong Description |
| I25b | Tiêu đề sau 1.1: **Các thao tác chính** — **cấm** “Sau thao tác chính”. Hành văn MSG/list lỗi: quy tắc **#15–#17** |

### I.7 Cột Default — checkbox & đơn vị nghỉ

| # | Quy tắc |
| - | ------- |
| I26 | Checkbox mặc định: **OFF** / **ON** — **không** dùng “Theo dòng”, “theo hệ thống” |
| I27 | Nhóm đơn vị nghỉ (終日休 / 半日休 / 時間休 / 分休): Default **OFF**; dòng **行追加** luôn OFF cả bốn; dòng **master** có thể ON sẵn theo loại nghỉ — ghi **một lần** tại item đại diện (#12 hoặc tương đương) |

### I.8 Bảng tên request type thường gặp (domain Attendance — khi MH có các option này)

| Option JP | Tên VN trong spec |
| --------- | ----------------- |
| 休暇 | Nghỉ |
| 残業 | OT |
| 研鑽 | research |
| 当直 | Trực |
| 休日出勤 | Đi làm ngày nghỉ |
| 事前残業 | Pre-OT |
| その他 | Other |

---


---
