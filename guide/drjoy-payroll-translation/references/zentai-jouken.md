# Sheet "Điều kiện chung" (JP gốc: `全体条件` hoặc `選択式全体条件`)

Checklist 31 mục điều kiện tổng quát của cả bộ spec tính lương AT0060 tại 1 bệnh viện. Cấu trúc bảng
giống nhau tuyệt đối giữa mọi bệnh viện: cột `#` (1-31), cột `Category` (nhãn VN cố định — **không đổi**
theo bệnh viện), cột nội dung trả lời (→ "Đối tượng/Nội dung tính lương" bên VN, dịch/tóm tắt riêng cho
từng bệnh viện).

## Chỉ đọc 2 cột trong spec JP gốc

Trong sheet `全体条件` JP gốc, **chỉ lấy 2 cột**:

1. `カテゴリ` (Category) — map sang tên VN cố định theo bảng dưới.
2. `給与連携の対象・内容` (nội dung câu trả lời cuối cùng) — dịch/tóm tắt vào cột "Đối tượng/Nội dung
   tính lương" bên VN.

Các cột khác trong bản JP gốc (`給与連携の対象・内容_選択肢`, `補足`, `記載例`, `補足等`,
`ヒアリングシート：...`) là hướng dẫn nội bộ của người viết spec JP, **không dịch, không đưa vào file
VN**, bỏ hẳn.

> Một số bệnh viện dùng bản mở rộng `選択式全体条件` — chọn đáp án A/B/C/... rồi tự map
> ra câu trả lời ở cột riêng (`給与連携の対象・内容_回答`). Nội dung 31 category giống hoàn toàn bản
> `全体条件` thường, chỉ khác hình thức nhập liệu nội bộ JP. Luôn lấy **giá trị đã chọn/câu trả lời cuối
> cùng**, không dịch danh sách option A/B/C/D.

> **Nguồn sự thật của bảng 31 category là [`rules/categories.json`](rules/categories.json)** — validator
> và mọi script đọc từ đó. Bảng dưới đây là bản đọc-nhanh-bằng-mắt, đồng bộ 1:1 — **sửa category thì sửa
> ở JSON**, không sửa ở đây.

## Bảng 31 category — JP gốc ⇄ VN chuẩn (cố định, không tự đổi)

| # | Category JP (nguyên văn) | Category VN chuẩn |
|---|---|---|
| 1 | 対象施設名 | Tên bệnh viện |
| 2 | 帳票オプション | WorkReportExcel |
| 3 | 勤務パターン | Work pattern |
| 4 | 雇用形態 | Workform |
| 5 | 職業 | Jobtype |
| 6 | 役職有無での条件分岐 | Chia điều kiện theo flag chức vụ |
| 7 | 該当なし（対象外）の項目 | Cột không thuộc đối tượng count |
| 8 | 対象項目の最小値 | Cột thuộc đối tượng count nhưng không có data |
| 9 | 所定時間（何時間から割増するかの基本の考え） | Giờ sở định |
| 10 | 控除時間 | Giờ khấu trừ |
| 11 | 無給休暇・有給休暇の定義と扱い | Nghỉ có lương, không lương |
| 12 | 深夜時間 | Giờ đêm |
| 13 | 休憩時間自動差引 | Trừ giờ nghỉ tự động |
| 14 | 勤務区分毎の割増 | Count xx/100 |
| 15 | 60時間超えの計算対象 | Mốc 60h |
| 16 | 1週間の起算日 | Ngày bắt đầu tuần |
| 17 | 日跨ぎ時の計上日 | Count khi xuyên ngày |
| 18 | 月跨ぎ時の計上日 | Count khi xuyên tháng |
| 19 | 週残業 | OT tuần |
| 20 | 月残業 | OT tháng |
| 21 | 24時以降開始の勤務 | Plan bắt đầu từ sau 24h |
| 22 | 手当（回数）の対象データ | Các cột count phụ cấp (số lần) |
| 23 | 祝日の考え | Ngày lễ |
| 24 | 時間項目の表記方法 | Format hiển thị cột count giờ |
| 25 | 月度の端数処理 | Làm tròn theo tháng |
| 26 | 所属名 | Phòng ban |
| 27 | コード指定条件 | Điều kiện chỉ định code |
| 28 | ユーザーの並び順 | Thứ tự hiển thị user |
| 29 | 出力フォーマット数・名称・対象 | Số lượng, tên, đối tượng template |
| 30 | 出力項目の説明文 | Description AT0060 |
| 31 | 参考資料（給与規定・サンプルデータなど） | Tài liệu tham khảo |

Category (tên mục) **cố định tuyệt đối** theo bảng trên ở tất cả bệnh viện. Chỉ dịch/tóm tắt nội dung
câu trả lời theo thực tế mỗi bệnh viện — văn phong dịch xem `terminology.md`.

Áp dụng chung cho cả bệnh viện dùng Template month và bệnh viện chỉ dùng Template day (xem
`hangmuc-tinh-luong.md` về khái niệm Template month/day). Nếu 1 bệnh viện cụ thể chỉ trả lời được vài
mục trong 31 mục (ví dụ chỉ dùng Template day, không cần hết các mục thiết kế cho Template month) —
đây là case bình thường thi thoảng gặp, **vẫn dịch đúng theo logic chung 31 category**, không tự chế ra
bộ category rút gọn riêng. Nếu bệnh viện đó thật sự cần xử lý khác, BA sẽ yêu cầu chỉnh theo ticket cụ
thể.

## Ghi chú riêng: category #4 và #5 — cách viết giá trị JP/EN

- **Category #4 (Workform)**: giữ JP + gloss theo **đúng entry category `workform` cố định trong
  [`rules/vocabulary.json`](rules/vocabulary.json)** — ví dụ `常勤(Fulltime)`, `常勤（派遣）(Fulltime Dispatch)`,
  `非常勤 (Parttime General)`. **KHÔNG dùng** style code hệ thống viết hoa kiểu cũ (`常勤 (FULL_TIME)`,
  `非常勤 (PART_TIME_GENERAL)`) — đó là rule đã bị thay thế 2 lần (xem `references/changelog.md`), file
  này từng quên đồng bộ nên có lúc bị lệch với bảng gloss. Rule gloss này áp dụng luôn cho MỌI sheet có
  nhắc Workform trong cùng file (Hạng mục tính lương, Bảng pattern), không chỉ category #4 này — xem
  `SKILL.md` nguyên tắc 7. Đọc trực tiếp `vocabulary.json` bằng `entries_by_category("workform")` (hoặc
  lọc tay theo `"category": "workform"`) để thấy TRỌN bộ — cả 7 giá trị tra cứu lẫn 3 rule dò lỗi cũ,
  không cần mở file riêng.
- **Category #5 (Jobtype)**: chỉ để nguyên JP, **không thêm gloss tiếng Việt** trong ngoặc (ví dụ viết
  `医師, 研修医`, không viết `医師 (bác sĩ), 研修医 (bác sĩ nội trú)`).

## Ghi chú riêng: category #2

JP gốc luôn ghi là `帳票オプション` (tuỳ chọn report) với option A/B/C/D (standard/custom/không dùng/đang
xem xét). Category VN dịch **cố định** là **"WorkReportExcel"** (viết liền không space, giống style tên
field/code hệ thống) cho mọi bệnh viện — không đổi tên theo loại report thực tế (Excel/PDF...), không
viết có khoảng cách "Work Report Excel".

Nội dung câu trả lời của category #2: nếu spec JP gốc đang dịch không đủ dữ kiện để trả lời chính xác
(nội dung thật đã được xác nhận riêng qua Q&A ticket, không nằm trong `全体条件` gốc), **tạm bỏ qua/để
trống nội dung**, không tự suy diễn.
