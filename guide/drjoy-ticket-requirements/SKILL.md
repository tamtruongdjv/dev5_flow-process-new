---
name: drjoy-ticket-requirements
description: >-
  Phân tích ticket Redmine Dr.JOY → requirements.md + sync Sheet 1.REQ (Dev) hoặc 1.VN_Report (Bug) + Q&A 2b tiếng Nhật.
  Impact analysis 3 phase (Scope → Verify bằng code → Decision audit) tự tìm màn hình ảnh hưởng, BA không cần chỉ định service/màn hình.
  Mode A gen mới; Mode B update REQ theo Q&A đã trả lời; Case A màn hình mới → bàn giao GenSpec; Case B ticket Released → update spec.
  Kích hoạt: "Phân tích ticket Redmine #{id}", "Áp dụng Q&A #{id}", "Merge spec #{id}" / "Update spec #{id}".
  KHÔNG DoD/DEV/Test; KHÔNG tự sửa docs/specs/ ở Mode A/B; ghi đè không chắc → confirm BA;
  mọi sửa requirements.md phải sync Sheet 1.REQ cùng lượt.
---

# Dr.JOY — Ticket Requirements + Q&A

Ticket Redmine → **REQ** (`requirements.md` + Sheet `1.REQ`) + **Q&A JP** (Sheet `2b` + `qa-proposed.md`).

Lệnh tối thiểu: **`Phân tích ticket Redmine #{id}`** — không cần chỉ định màn hình hay service. Phase B tự dò từ code; BA chỉ định tay dễ thiếu/sai phạm vi.

> **Chấm điểm skill / kiểm tra bằng chứng hoạt động thật:** xem [`references/evidence-log.md`](references/evidence-log.md) — log các lượt Mode B chạy trên ticket Redmine + Sheet thật (không phải unit test, không phải kịch bản dựng), verify qua API thô, gồm cả các lượt PASS 0 vòng sửa lẫn lịch sử lỗi từng xảy ra ([`references/fail-cases.md`](references/fail-cases.md)). Số đo thời gian + phép tính tiết kiệm: [`timing-log.md`](references/timing-log.md), [`impact-log.md`](references/impact-log.md).

---

## Đọc file nào — routing bắt buộc

> SKILL.md là file **duy nhất luôn nạp**. Mọi chi tiết nằm ở `references/`.
> **Chỉ đọc file khớp tình huống** — không đọc cả thư mục.

**Luôn đọc trước mọi ticket (5 file) — không có ngoại lệ:**

| File | Cho việc |
| ---- | -------- |
| [`ticket-type-router.md`](references/ticket-type-router.md) | Phân loại ticket → profile S/M/L → cổng chất lượng |
| [`impact-analysis-checklist.md`](references/impact-analysis-checklist.md) | Phase A/B/C — ma trận ảnh hưởng, nguồn điều tra |
| [`accuracy-checklist.md`](references/accuracy-checklist.md) | **Bắt buộc trước khi chốt Description.** Fact vs Decision, same-subject verification, terminology self-audit, lọc bullet nội bộ, thứ tự trình bày |
| [`terminology.md`](references/terminology.md) | **Từ điển bắt buộc.** Mọi cụm VN đặt cho tên MH / item / field phải tra ở đây trước, kể cả khi thấy "hiển nhiên" |
| [`writing-rules.md`](references/writing-rules.md) | Văn phong, quy tắc JP + `(VN)`, bold 3 chỗ |

> **Không tự dịch theo cảm tính.** 休暇簿 = `Dayoff Report` (NEVER "sổ nghỉ"), 勤務管理簿 = `Work Report`,
> 帳票 = `Report`, 雇用形態 = `Workform`, record/dòng = `bản ghi`, pulldown/option = `option` (không "lựa chọn"),
> 「xuất」= `export`, 「tải dữ liệu」= `download`, 「dữ liệu」= `data`, 「nhãn」= `text label` (**tuyệt đối không** dùng "nhãn").
> Từ mượn giữa câu viết **thường** (`user`, `data`, `export`…) — chỉ hoa đầu câu.
> Từ không có trong từ điển → giữ JP + ghi cụm VN mô tả, và báo BA để bổ sung từ điển.
>
> **Dấu chấm cuối bullet:** chỉ câu **đủ chủ ngữ + vị ngữ** mới có `.`
> Cụm danh từ, bullet mảnh, phần sau dấu `:`, sub-bullet → **không chấm**.
> **Không còn ngoại lệ nào** — kể cả `• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện` (đảo ngược chốt cũ 2026-08-03, chốt lại 2026-08-12: đây là cụm, không phải câu đủ S+V, **không** chấm cuối).
> **Số lượng viết chữ số:** `2 option`, `3 loại` — không `Hai option`.
> **Chữ cái đầu mỗi bullet viết hoa.**

> **Sắp xếp Hiện tại (chốt BA 2026-08-07):** fact của màn hình/tính năng **đang sửa** đứng trước;
> màn hình/option khác **đã Release** chỉ để tham chiếu → đẩy xuống **bullet cuối**, ghi rõ
> `(Tham khảo — đã Release, ticket này không sửa)`.
> **Cắt bớt, đừng liệt kê thừa:** bỏ field/số liệu không phải căn cứ cho một quyết định trong Update;
> bỏ chi tiết implementation chỉ có ý nghĩa phòng lỗi kỹ thuật (escaping, …); không lặp qualifier
> (vd. "(bản Excel)") khi BA đã xác nhận chỉ còn một dạng.
> **Viết ngắn gọn, rõ ý** — tách bullet dài, dùng `[Tên file = …]` / `[Tên sheet = …]`, bỏ ý đã lặp;
> chi tiết: `writing-rules.md` §Viết ngắn gọn.
> **`N option:`** — không viết "N option giữ nguyên ý nghĩa hiện có:".
> **Ràng buộc kỹ thuật nội bộ Dev** (vd. "FE/BE phải mở rộng đồng thời") và **tiêu chí nghiệm thu đã có
> sẵn trong ticket gốc** → ghi ở `qa-proposed.md` trace/decision audit, **không** đưa vào REQ Description.
> **Đừng đoán rồi ghi "chưa xác định được".** Trace code kỹ trước — nếu code cho câu trả lời rõ ràng
> thì viết thẳng fact đó; chỉ để "chờ chốt Q&A" cho phần thật sự cần quyết định nghiệp vụ của BA/JP.

Toàn bộ rule trên đã được `validate_requirements.py` kiểm tra tự động qua
[`forbidden-terms.json`](references/forbidden-terms.json) — chạy validate trước khi sync, đừng chờ BA phát hiện.

**Đọc thêm theo tình huống:**

| Gặp tình huống này | Đọc file |
| ------------------ | -------- |
| Bắt đầu viết Description REQ | [`req-structure.md`](references/req-structure.md) + [`requirements-template.md`](references/requirements-template.md) |
| Chuyển từ REQ sang sinh Q&A | [`req-qa-traceability.md`](references/req-qa-traceability.md) |
| Viết câu hỏi JP cho tab `2b` | [`qa-template.md`](references/qa-template.md) |
| Ma trận xong, muốn rà sót export/filter/format | [`qa-coverage-checklist.md`](references/qa-coverage-checklist.md) |
| Màn ảnh hưởng **chưa có** spec trong `docs/specs/` | [`code-investigation.md`](references/code-investigation.md) |
| Ticket đụng nhiều loại luồng (setting + request + export) | [`flow-type-catalog.md`](references/flow-type-catalog.md) |
| Sắp chạy sync lên Sheet `1.REQ` | [`investigation-req-sync.md`](references/investigation-req-sync.md) |
| Ghi Q&A lên Sheet `2b` / `2.Q&A` | [`investigation-qa-sync.md`](references/investigation-qa-sync.md) — kèm chạy `validate_qa.py` + `color_qa_priority.py`, xem §Q&A validation bên dưới |
| Ticket tracker = Bug | [`bug-template.md`](references/bug-template.md) |
| Ticket có phần Mobile / cặp AP90xx, hoặc ticket có nhắc「モバイル」/"Mobile" dưới bất kỳ hình thức nào | [`web-mobile-mapping.md`](references/web-mobile-mapping.md) — **đọc TRƯỚC khi code-search**; không code-search xong rồi tự kết luận "không có Mobile" chỉ vì không thấy code path trong repo đã clone (BA review 2026-08-15, loi that #269855: code-search chỉ ra `service-mobile-front` không có UI, kết luận nhầm trong khi mapping đã chốt sẵn cặp AP9014 — code UI mobile thường nằm ở repo native app không được clone) |
| Ticket liên quan payroll / 給与 | [`payroll-req-mode.md`](references/payroll-req-mode.md) |
| Mục 2 Reference của requirements | [`reference-documents.md`](references/reference-documents.md) |
| Ticket đụng report/export (PDF, Excel, format output) | [`domain-facts.md`](references/domain-facts.md) — sự thật nghiệp vụ đã chốt, tránh hỏi lại cái đã biết |
| BA cần gửi Dev/Tester schema `requirements.md` để build tool đọc tự động | [`requirements-output-spec.md`](references/requirements-output-spec.md) — hợp đồng cấu trúc, không phải quy trình BA |
| **Case A** — màn hình mới, chưa có spec | [`spec-generation-flow.md`](references/spec-generation-flow.md) |
| **Case B** — ticket Released, cần update spec | [`spec-generation-flow.md`](references/spec-generation-flow.md) + [`srs-update-flow.md`](references/srs-update-flow.md) |
| Chạy quét định kỳ / auto-run | [`auto-run.md`](references/auto-run.md) |
| Draft xong, muốn tự soát lỗi đã từng mắc | [`fail-cases.md`](references/fail-cases.md) |
| Cần bằng chứng skill chạy đúng trên ticket thật (chấm điểm, audit) | [`evidence-log.md`](references/evidence-log.md) |

**Setup lần đầu / đổi máy:** [`config.example.md`](references/config.example.md) — đường dẫn repo, spreadsheet ID, credentials.

Không đọc `SUMMARY.md` / `CURRENT-STATE.md` / `timing-log.md` / `hybrid-architecture.md` khi làm ticket — đó là tài liệu lịch sử phát triển skill.

---

## BA Preview Gate（bắt buộc — chốt BA 2026-08-21）

Trước khi ghi/sửa bất kỳ artifact nào sau đây, agent **PHẢI** gửi bản **preview trong chat** cho BA check, và **CHỈ** được ghi file / sync Sheet khi BA trả lời rõ ràng kiểu「OK」/「được」/「update đi」:

| Khi | Preview gì |
| --- | ---------- |
| Mode A — gen mới | Toàn bộ bảng REQ + Q&A JP (+ Reference Documents nếu có) |
| Mode B — áp Q&A vào REQ | Diff từng REQ đổi (cũ → mới) + Q nào được áp / bỏ qua |
| Sửa Description / header MH / Notes sau feedback BA | Đoạn sẽ sửa (cũ → mới) |

**Quy trình:**

```text
① Draft preview trong chat — KHÔNG Write / KHÔNG sync Sheet
② BA comment sửa → agent gửi lại preview đã chỉnh — vẫn chưa ghi file
③ Lặp đến khi BA OK toàn bộ
④ Chỉ lúc đó mới: ghi requirements.md / qa-proposed.md → validate → sync Sheet **1 lần**
```

**CẤM:** ghi file rồi mới nhờ BA sửa từng vòng (update → BA sửa → update lại).

**Ngoại lệ:** BA lệnh tường minh「sửa thẳng / sync luôn / không cần preview」.

---

## Mode A — Phân tích ticket (mặc định)

```text
① Router          → ticket-type-router.md: tracker, profile S/M/L, flow types
② DELTA           → ticket thay đổi gì so với hiện tại? (1–3 câu)
③ Phase A         → Scope discovery: ticket + spec "Các màn hình liên quan"
④ Phase B         → Verify & extend bằng code: bỏ màn không đụng, thêm màn bị kéo theo
⑤ Phase C         → Decision audit matrix: mỗi màn confirmed × field/logic đổi
⑥ Nhánh A hay B   → có draft BA trên 1.REQ (A) hay ticket trắng (B)
⑦ Draft           → soạn REQ + Q&A (trong chat / bộ nhớ) theo req-structure — **chưa ghi file**
⑦.5 Preview Gate  → gửi preview chat → chờ BA OK（xem §BA Preview Gate）— BA comment → chỉnh preview, lặp đến OK
⑧ Ghi file        → requirements.md + qa-proposed.md (chỉ sau BA OK)
⑧.5 Đồng bộ dev5-flow-process → notify-next-step.ps1 (xem §Đồng bộ dev5-flow-process bên dưới) — CHỈ 1 lần khi requirements.md được tạo lần đầu (Mode A), không lặp lại ở các vòng Mode B sau
⑨ Fact-check      → accuracy-checklist.md — BẮT BUỘC, không được bỏ qua dù ticket nhỏ
⑩ Decision audit  → mỗi bullet Update chưa chốt → Q hoặc「Đã chốt」/「Không hỏi」
⑪ Checklist A～F  → chỉ mục liên quan DELTA (lưới an toàn, phụ)
⑫ Validate Q&A    → validate_qa.py qa-proposed.md — BẮT BUỘC trước khi ghi lên Sheet (từ tiếng Anh chen JP, ngắt dòng, kính ngữ)
⑬ Sync            → sync_req_to_sheet.py → 1.REQ; ghi tab 2b/2.Q&A; color_qa_priority.py → tô đỏ High
⑭ Cổng chất lượng → router §4, ERROR = 0
```

Phase A/B/C chi tiết: [`impact-analysis-checklist.md`](references/impact-analysis-checklist.md) §2.

**Câu hỏi gốc Decision audit** (mỗi bullet Update):
> Dev implement bullet này mà không hỏi KH — có bị kẹt không?
> Có → gen Q. Đã chốt (ticket/slide/code) →「Đã chốt」. Ngoài DELTA →「Không hỏi」.

**Trace downstream từ DELTA** — không checklist cố định, suy theo loại thay đổi:

| DELTA thuộc loại | Quyết định thường phải chốt |
| ---------------- | --------------------------- |
| Option / pulldown / radio UI mới | Label, default, text JP, giữ hay reset |
| Đổi cách export / output | Cấu trúc file, granularity, **tên file / tên sheet** nếu artifact mới, ZIP vs xlsx |
| Filter / tiêu chí lọc | Record thiếu field, xuyên ngày/tháng, sort |
| Rule nghiệp vụ / quỹ | Validate, approve/reject, màn hiển thị liên quan |
| Setting ON/OFF | Data cũ, batch, toggle ON→OFF→ON |

Mỗi ticket DELTA khác → bộ Q khác. **Không** mirror Q&A ticket Released.

**`qa-proposed.md` bắt buộc có:** DELTA · confirmed screens (Phase B) · decision audit matrix · mục「Không hỏi」+ lý do · câu hỏi JP map 1-1 · trace nguồn code/spec đã đọc (**không** copy vào Description REQ).

---

## Đồng bộ dev5-flow-process (mới — bổ sung 2026-08-24)

Sau bước ⑧ ở **Mode A** (requirements.md được ghi lần đầu, đã qua BA Preview Gate) — đẩy
1 bản sang repo `dr-joy/dev5-flow-process` (không đổi vị trí `docs/tickets/{id}/requirements.md`
hiện tại — file đó vẫn là master, Sheet `1.REQ` vẫn sync như cũ) và báo Dev/Tester vào làm.
**Không** chạy lại bước này ở các vòng Mode B (áp Q&A) — chỉ báo 1 lần khi có bản requirements
đầu tiên cho ticket, tránh spam group mỗi lần sửa Q&A.

```powershell
~/.claude/skills/dev5-flow-scaffold/scripts/ensure-ticket-folder.ps1 -TicketId {id} -AutoCreate
~/.claude/skills/dev5-flow-scaffold/scripts/write-ticket-output.ps1 `
    -TicketId {id} -FileName requirements.md -ContentPath docs/tickets/{id}/requirements.md
~/.claude/skills/dev5-flow-scaffold/scripts/notify-next-step.ps1 `
    -TicketId {id} -CompletedRole BA -FileName requirements.md `
    -RedmineUrl https://redmine.drjoy.jp/issues/{id} `
    -GithubFileUrl <link file vừa push ở bước write-ticket-output.ps1>
```

`notify-next-step.ps1` chỉ build sẵn nội dung + rule POST TO (TO Dev + Tester trong group Dev5,
lọc theo tên chứa `BE`/`TE`) — Claude thực hiện phần MCP `drjoy-group-mcp` (tìm bài cũ về ticket
trước, có rồi thì comment, chưa có thì post mới) và **luôn show nội dung cho BA duyệt trong chat
trước khi post**, theo đúng chi tiết ở `dev5-flow-scaffold/SKILL.md` mục 4. Nếu ticket chưa có
sprint version hợp lệ trong `dev5-flow-process`, `ensure-ticket-folder.ps1` sẽ dừng và báo cần
confirm sprint thủ công — không tự đoán.

---

## Mode B — Update REQ theo Q&A đã trả lời

Trigger: Q&A sang Resolved/Done/Rejected, hoặc lệnh `Áp dụng Q&A #{id}`.

```text
① Kiểm tra requirements.md / Sheet có bị sửa tay từ lần skill ghi cuối không → nếu có, xem §BA sửa tay
② Đọc Q&A Sheet 2b (hoặc qa-proposed.md) → lọc Q đã có câu trả lời rõ
③ Map từng Q → bullet Update tương ứng trong requirements.md; ghi lại **đúng số REQ id** đang sửa
④ Soạn diff preview (cũ → mới) từng REQ đổi — **chưa ghi file**
④.5 Preview Gate → gửi preview chat → chờ BA OK（xem §BA Preview Gate）— BA comment → chỉnh preview, lặp đến OK
⑤ Ghi file: sửa bullet đã OK; KHÔNG động vào mục「Hiện tại」và các REQ không liên quan
⑥ Có REQ đổi → thêm cột "Update yyyy/mm/dd" mới (xem §Cột Update bên dưới)
⑦ Sync bằng `sync_req_to_sheet.py {ticket} --update-col yyyy/mm/dd --allow-req <id> [--allow-req <id> ...]`
   — **bắt buộc** truyền đúng REQ id vừa sửa ở bước ③⑤, mỗi id một `--allow-req`
```

Answer mơ hồ / còn New / Doing → **không** update, để nguyên.

**Cấm tuyệt đối find & replace hàng loạt trên `requirements.md` (chốt BA 2026-08-20, sự cố #273663) — có guard tự động chặn, không chỉ là rule văn bản:** kể cả khi có quyết định đổi thuật ngữ/wording áp dụng **toàn ticket** (vd. đổi gloss VN cho một từ JP), **KHÔNG** chạy thay thế chuỗi trên cả file — việc đó sửa luôn vào Description của các REQ **không thuộc phạm vi Q&A đang áp dụng**, tức là sửa vào bản REQ gốc đã Approved mà BA không yêu cầu. Quyết định thuật ngữ mới **chỉ áp dụng cho phần chữ thực sự đang được viết/sửa ở REQ đang Mode B** — REQ khác giữ nguyên y hệt bản cũ (kể cả wording cũ), đến khi chính REQ đó có Q&A/Mode B riêng mới cập nhật theo thuật ngữ mới. Nếu BA muốn áp dụng ngay cho toàn bộ ticket, phải hỏi lại xác nhận rõ ràng "áp dụng cho REQ nào" trước khi sửa — không tự suy đoán là "toàn ticket" từ một câu chốt thuật ngữ chung chung.

**Guard `--allow-req` (bắt buộc ở Mode B/`--update-col`):** `sync_req_to_sheet.py` tự so Description hiện tại với snapshot lần sync trước (`.skill-state.json`). REQ nào đổi mà **không** được khai báo qua `--allow-req <id>` → script **dừng, exit 4, không ghi gì lên Sheet**, in rõ REQ id nào bị flag + gợi ý lệnh đúng hoặc gợi ý revert. Không có cách nào bỏ qua guard này ngoài khai báo đúng `--allow-req` — không có flag "bỏ qua kiểm tra". Ticket không REQ nào đổi → script tự báo và **không tạo cột Update** (tránh cột rỗng thừa, sự cố #273663 phát hiện 2026-08-20).

**REQ chưa từng Approved → sửa thẳng, KHÔNG tạo cột Update (chốt BA 2026-08-21):** sau Mode A, REQ ở Status **In Progress** (còn chờ Q&A) — khi Q&A đó Resolved/Closed và agent điền tiếp vào Description, đây vẫn là **hoàn thiện bản draft lần đầu**, không phải "sửa sau khi chốt". Script tự nhớ REQ nào **đã từng đạt Status Approved** (field `locked` trong `.skill-state.json`, tự động, không cần khai tay); REQ chưa từng `locked` thì:
- Không tính là "thay đổi" khi xét có tạo cột Update hay không (`has_any_change`).
- Không bị guard `--allow-req` chặn — không cần khai báo REQ đó dù Description đổi.
- Nếu cột Update vẫn được tạo vì REQ khác **đã Approved** đổi tiếp, ô Update của REQ chưa-locked này để **trống** (không ghi "Giữ nguyên" — vì nội dung có đổi thật, chỉ là chưa có "bản chốt" nào để so sánh).

Chỉ khi REQ đã **Approved** rồi mà sau đó Description đổi tiếp (sửa lại quyết định đã chốt, Q&A mới mở lại,…) → mới tính là delta cần theo dõi: bắt buộc `--allow-req`, và cột Update áp dụng track-changes như bình thường.

**BA sửa tay:** BA hay sửa thẳng `requirements.md` cho nhanh. Script tự phát hiện (hash lệch so với bản skill ghi lần cuối) → **dừng, exit 2, không ghi gì lên Sheet**. Hỏi BA một lần: cố ý sửa hay áp update lên?

```bash
# BA xác nhận cố ý → bản của BA thành mốc mới, lần sau không hỏi lại
python scripts/sync_req_to_sheet.py {ticket} --ack-ba-edit --update-col yyyy/mm/dd
```

Xác nhận này nghĩa là *"đừng revert sửa của tôi"*, **không** phải *"đừng bao giờ đụng ticket này"* — Q&A mới về sau vẫn được áp, nhưng áp **trên nền bản của BA**. Tuyệt đối **không** tự trộn sửa tay của BA với update của skill. Chi tiết: [`auto-run.md`](references/auto-run.md) §4.

**Cảnh báo này LUÔN bật ở bước ⑦ Mode B — không phải dấu hiệu lỗi (kiểm chứng thật trên ticket #269855, 2026-08-21):** agent tự sửa `requirements.md` bằng Edit tool ở bước ⑤ rồi mới gọi `sync_req_to_sheet.py` ở bước ⑦ — script chỉ biết so hash **tại thời điểm gọi**, không biết ai vừa sửa, nên hash luôn lệch so với bản ghi từ lần sync trước (chính là Mode A). Đây **không phải** BA sửa tay ngoài luồng — chỉ cần agent đã tự đối chiếu nội dung *trước khi sửa* khớp với `req_snapshot` cũ (chứng minh không ai khác đụng vào giữa hai lượt) thì chạy `--ack-ba-edit` ngay, không cần hỏi lại BA.

---

## Case A / Case B — spec màn hình

| | Khi nào | Làm gì |
| - | ------- | ------ |
| **Case A** | Phase B ra màn hình **chưa có** `docs/specs/at00xx.md` | Bàn giao skill `drjoy-attendance-ba` GenSpec; REQ ghi tóm tắt + link sang spec |
| **Case B** | Ticket sang **Released** và BA lệnh update | Map REQ → đúng item trong spec; chỉ sửa item đổi, giữ nguyên phần còn lại |

Chi tiết: [`spec-generation-flow.md`](references/spec-generation-flow.md).
**Case B vẫn cần BA lệnh rõ** — Released chỉ là điều kiện cần, không tự động ghi đè spec.

---

## Dual-file: `requirements.md` ↔ Sheet `1.REQ`

**Master = `docs/tickets/{id}/requirements.md`** (repo, version control).
**Mirror = Investigation tab `1.REQ`** — nơi team đang xem trong giai đoạn chuyển tiếp.

Hai nơi phải **khớp nội dung**. Format khác nhau là bình thường: Markdown không có màu, Sheet có bold / gạch / màu.

| Rule | |
| ---- | - |
| Sửa `.md` → sync Sheet **cùng lượt** | `python scripts/sync_req_to_sheet.py {ticket}` — chưa sync thì chưa được báo xong |
| Không ghi thẳng Sheet | Không dùng MCP `update_sheet_values` cho cột Description (mất bold) |
| Sửa `qa-proposed.md` / audit mà đổi nội dung REQ | Phải cập nhật `requirements.md` rồi sync, cùng lượt |

### Không dựa vào trí nhớ để đảm bảo khớp — script tự đọc lại và xác nhận (chốt BA 2026-08-12)

Lỗi thật đã xảy ra: sửa `.md` xong, chạy `validate_requirements.py` (PASS), rồi **quên** chạy sync — không có gì báo Sheet đang là bản cũ. `validate_requirements.py` chỉ kiểm tra nội dung `.md`, không biết Sheet có khớp hay không.

**Đã sửa tận gốc:** `sync_req_to_sheet.py` giờ tự đọc lại Sheet ngay sau khi ghi và so với `.md` — không chỉ tin "chạy không lỗi = thành công":

```bash
python scripts/sync_req_to_sheet.py {ticket}
# ...synced Sheet 1.REQ (REQ + Reference)
# ...da doc lai Sheet — khop voi .md      <- dong nay LUON phai xuat hien
```

Không thấy dòng cuối, hoặc thấy `[!] ... Sheet VAN LECH` → **chưa xong**, đọc danh sách REQ#/Reference# bị nêu ra rồi sửa lại.

**Muốn kiểm tra độc lập bất cứ lúc nào** (không sửa gì, chỉ muốn biết hiện trạng có khớp không) — chạy riêng:

```bash
python scripts/check_md_sheet_sync.py {ticket}
```

Script đọc **nội dung thật** trên cả hai phía (không suy đoán qua hash) rồi so từng REQ# / Reference#.

### Cột `Update yyyy/mm/dd`

Mỗi lượt Mode B **có REQ đổi** → thêm **một cột mới** bên phải, cột cũ giữ nguyên:

| Hàng REQ | Ghi trong ô cột Update |
| -------- | ---------------------- |
| Không đổi | `Giữ nguyên` (đúng chuỗi này) |
| Có đổi | ~~gạch bỏ~~ nội dung cũ + nội dung mới **màu xanh** |

Cột thứ 2, thứ 3… xử lý y hệt, mỗi cột là delta so với **cột Update liền trước**. Ticket chưa từng Mode B → **không** có cột Update, không gạch không màu. Mode B chạy mà không REQ nào đổi → **không** tạo cột.

```bash
python scripts/sync_req_to_sheet.py {ticket} --update-col yyyy/mm/dd
```

Script tự chèn cột, tự tính delta, tự gạch + tô xanh. Mốc so sánh lưu ở `docs/tickets/{id}/.skill-state.json` — **không xoá file này**. Chi tiết: [`investigation-req-sync.md`](references/investigation-req-sync.md) §3.

Ticket mới chưa có spreadsheet ID → tạo `docs/tickets/{id}/sheet.json` với `{"spreadsheet_id": "..."}`.

---

## Q&A — validate + tô màu bắt buộc trước khi báo xong (chốt BA 2026-08-12)

Q&A trước đây **không có máy kiểm nào** (khác REQ đã có `validate_requirements.py`) — nguyên nhân trực tiếp của lỗi từ tiếng Anh chen vào câu JP (`User Detail`). Từ giờ bắt buộc 2 bước sau **trước khi báo Q&A đã xong**, không phải tùy chọn:

```bash
# ① Chạy TRƯỚC khi ghi lên Sheet — chặn từ tiếng Anh chen JP, nhắc ngắt dòng/kính ngữ
python scripts/validate_qa.py docs/tickets/{id}/qa-proposed.md

# ② Chạy SAU khi ghi Priority lên Sheet — tô đỏ tự động cho High, không cần công thức tay
python scripts/color_qa_priority.py {id}
```

`validate_qa.py` chỉ đọc được bảng `## Câu hỏi JP` trong `qa-proposed.md` — bảng này phải luôn cập nhật **cùng lượt** với nội dung ghi lên Sheet (giống nguyên tắc `.md` ↔ Sheet của REQ), nếu không validator sẽ kiểm tra bản cũ, không phải bản thật đã gửi khách.

**Văn phong Q&A (chốt BA 2026-08-12 — bổ sung `writing-rules.md` §Q&A):**
- Option/danh sách liệt kê trong câu hỏi → mỗi item **một dòng riêng**, không dồn vào một câu dài.
- Kết thúc một câu (。) → xuống dòng. Chỉ viết chung một đoạn khi các câu **bắt buộc phải đi cùng** (cùng một ý không tách được).
- Mô tả option/phương án (A)/(B) → được dùng thể ngắn (từ điển: する/だ) thay vì masu — chỉ câu hỏi chính gửi khách mới cần thể lịch sự (です/ます).
- Không chèn từ tiếng Anh mô tả khái niệm (vd. "User Detail") vào câu JP — khách JP không cần; `validate_qa.py` chặn cứng, allowlist chỉ gồm mã màn hình (`AT/AP` + số) và tên sản phẩm/định dạng (Excel, PDF, ZIP, CSV...).

---

## NEVER

**Ghi đè**
- Không ghi đè bừa REQ / Q&A / Sheet / spec — **không chắc → confirm BA**.
- Không sửa `requirements.md` mà bỏ sync `1.REQ` cùng lượt.
- Không update REQ khi answer mơ hồ (New / Doing / Resolved chưa rõ).
- Không sửa `docs/specs/` trừ khi BA lệnh Merge/Update spec (Case B); không tạo `spec-delta-*.md`.

**Q&A / REQ**
- Không gen Q&A chỉ từ checklist cố định hay mirror ticket Released — **bắt buộc Decision audit từ DELTA + REQ**.
- Không hỏi ngoài DELTA, không hỏi format đã ngừng dùng (FC-05).
- Không bỏ sót quyết định Dev cần khi DELTA kéo theo artifact mới (đổi export → tên file/sheet).
- Description REQ và câu `2b` **không** ghi「theo SRS」「§…」— chỉ hiện trạng nghiệp vụ; trace nguồn để trong `qa-proposed.md`.
- Không tách cùng một nội dung thành nhiều REQ theo layer UI / output / NFR.

**Phạm vi**
- Không tự chốt phạm vi theo lời BA chỉ định màn hình — vẫn chạy Phase B để verify và mở rộng.
- Không viết REQ cho màn hình Phase B loại bỏ.

---

## Cấu trúc REQ — tóm tắt

| Nhánh | Khi nào | Rule |
| ----- | ------- | ---- |
| **A** | `1.REQ` đã có draft BA | Bám khung số REQ + MH của BA — refine only |
| **B** | `1.REQ` trống | Gen từ ma trận Phase B/C + spec/code |

Mặc định **1 REQ / màn hình**; tách nhiều REQ cùng màn chỉ khi **≥2 cụm độc lập**. **Cấm** tách cùng nội dung theo layer. Chi tiết [`req-structure.md`](references/req-structure.md).

Skill **không cam kết 100%** — BA review bắt buộc.

---

## Trigger / RACI

| Lệnh | Workflow |
| ---- | -------- |
| `Phân tích ticket Redmine #{id}` | Mode A |
| `Áp dụng Q&A #{id}` | Mode B |
| `Merge spec #{id}` / `Update spec #{id}` | Case B → `spec-generation-flow.md` |
| `Điền nguyên nhân BA bug #{id}` | `1.VN_Report` phần BA → `bug-template.md` |

| Việc | Agent | BA |
| ---- | ----- | -- |
| Draft REQ + Phase A/B/C + Decision audit + Q&A | R | A review |
| Sync `1.REQ` + ghi `2b` + `qa-proposed.md` | R | A review |
| Update `docs/specs/` (Case B) | R khi có lệnh | **A ra lệnh** |

Ước lượng: Mode A profile S/M/L ≈ 3–8′ / 5–10′ / 10–20′; Mode B ≈ 3–10′; BA review ≈ 5–15′/ticket. **Tần suất + tiết kiệm/tháng:** [`impact-log.md`](references/impact-log.md) (3–12 ticket Dev/tháng; tháng ít 3–4, tháng nhiều 11–12 — BA xác nhận 2026-08-21).
