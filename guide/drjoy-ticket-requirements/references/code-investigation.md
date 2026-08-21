# Code Investigation — Fallback khi chưa có SRS

> Dùng trong **Mode A phân tích ticket**（skill `drjoy-ticket-requirements`）— **không** thay GenSpec（skill `drjoy-attendance-ba`）.
>
> **Nguyên tắc:** `docs/specs/at*.md` = SRS đã reverse-engineer; **nếu thiếu file** → **bắt buộc** đọc code để lập ma trận impact / Q&A. Code = **hiện trạng thực tế**; slide = **yêu cầu mới**.

---

## 1. Thứ tự nguồn（Mode A）

| Ưu tiên | Nguồn | Vai trò |
| ------- | ----- | ------- |
| 1 | Slide / Figma / ticket | **Yêu cầu KH** — cần làm gì |
| 2 | `docs/specs/at*.md` | SRS repo — màn **đã GenSpec** |
| 3 | **Source code** | **Hiện trạng** — màn chưa có SRS; batch; logic BE |
| 4 | `terminology.md` | Tên tab/field chuẩn |

**Không có SRS ≠ bỏ qua màn.** → Grep code theo mã MH / keyword entity.

---

## 2. Repo Attendance（multi-root workspace）

| Repo | Dùng để |
| ---- | ------- |
| **`web-drjoy`** | FE: `src/app/pages/at/` — UI, tab, popup, routing AT00xx |
| **`service-attendance`** | BE: rule nghiệp vụ, API request/approve, 休暇残, validate |
| **`web-drjoy/.../ja.json`** | MSG JP nguyên văn |
| **`service-batch`** | Job đêm（vd. Job047 失効） |
| **`service-mobile-front`** / app mobile | AP90xx khi ticket ảnh hưởng Mobile |

Path tương đối workspace — xem [`drjoy-attendance-ba/references/config.example.md`](../../drjoy-attendance-ba/references/config.example.md).

---

## 3. Cách grep / đọc（impact analysis）

### 3.1 Theo mã màn

```text
web-drjoy     — AT0024, AT0027, at0024, pages/at/
service-attendance — tên service/controller/entity liên quan MH
```

### 3.2 Theo entity / rule ticket

| Entity ticket | Gợi ý pattern grep |
| ------------- | ------------------ |
| 失効 / 休暇残 | 失効, expire, Job047, remaining, 残数, grant |
| 申請 / approve | request, approve, reject, unapprove, 承認, 却下, 非承認 |
| Export CSV | export, csv, download, 出力 |
| Setting AT0027 | AT0027, basicSetting, 基本設定 |

### 3.3 Mục tiêu điều tra

| Cần trả lời | Nơi đọc |
| ----------- | ------- |
| MH nào dùng entity này | FE routing + BE caller |
| Luồng create → approve → history | BE service chain |
| MSG validate hiện tại | `ja.json` + BE throw message |
| Batch ảnh hưởng quỹ | `service-batch` + Job name |
| Tab con cùng MH | FE component / tab id |
| Mobile tương đương | mapping sheet + mobile repo |

Ghi kết quả vào `qa-proposed.md` mục **Code trace**（file path ngắn, không dump code vào REQ）.

---

## 4. Khi nào bắt buộc đọc code

| Tình huống | Bắt buộc? |
| ---------- | --------- |
| Màn trong ma trận impact **không có** `docs/specs/at*.md` | **Có** |
| Ticket đụng batch / Job | **Có**（`service-batch`） |
| Ticket đụng validate MSG / approve logic | **Có**（BE + ja.json） |
| Màn đã có SRS **đủ** cho entity ticket | Khuyến nghị spot-check code nếu SRS cũ |
| Profile **S** — 1 MSG nhỏ, SRS đã có | Có thể chỉ SRS |

**Profile M/L:** luôn code + SRS.

---

## 5. Gán 優先度 High / Normal（REQ）

Sau impact matrix + grep code, gán **High** / **Normal** / **Low** cho từng REQ — **không** mặc định toàn High.

| Mức | Dấu hiệu（code + nghiệp vụ） |
| --- | --------------------------- |
| **High** | Luồng chính user/admin; setting **gate** ảnh hưởng request/approve; validate / tiêu thụ quỹ; batch Job; data integrity; Mobile song song Web khi ticket đụng |
| **Normal** | Export / report / download phụ; hiển thị lịch sử không chặn luồng; 帳票 secondary; ít caller BE |
| **Low** | Text/UI phụ; edge hiếm; có thể defer |

**Thứ tự bảng REQ:** sort **High → Normal → Low**, rồi **đánh lại ID** 1, 2, 3…

Không chắc → ghi **In Progress** + Q&A; không đoán High để “đẹp bảng”.

---

## 6. Output — không lẫn với GenSpec

| Skill ticket-requirements | Skill GenSpec |
| ------------------------- | ------------- |
| Dùng code để **tìm phạm vi ảnh hưởng + câu hỏi Q&A** | Dùng code để **viết SRS đầy đủ** |
| REQ / Q&A **non-tech**（không class/API trong Description giao VN） | Spec 7 cột chi tiết MSG/UI |
| Ghi **Code trace** trong `qa-proposed.md`（BA/Dev review） | `docs/specs/at00xx.md` |

Sau khi ticket chốt → BA có thể **GenSpec** màn chưa có SRS theo bản mới.

---

## 7. Giới hạn

- Code = **hiện tại prod/dev branch** — có thể lệch slide（KH muốn đổi）→ Q&A vẫn cần confirm KH.
- Không cam kết grep một lần tìm hết mọi edge case — ma trận + flow type vẫn bắt buộc.
- Repo không có trong workspace → báo BA; grep SRS + slide only.

---

## 8. Ví dụ #273663

| Màn | SRS repo | Fallback code |
| --- | -------- | ------------- |
| AT0024 | ✅ `at0024.md` | Spot-check popup 有効期限 |
| AT0049 | ✅ `at0049.md` | — |
| AT0027 | ❌ chưa GenSpec | **grep** `AT0027`, setting 申請種類 |
| AT0029 download | ❌ | **grep** export 休暇残 |
| Job047 | ❌ | **grep** `Job047` trong `service-batch` |

Nếu lúc Mode A đã grep code → sẽ thấy AT0049, batch, approve chain **không cần** Q&A cũ.
