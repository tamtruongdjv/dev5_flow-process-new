# Mode REQ — Ticket Tính lương（給与連携）

> Mẫu overview: Redmine [#265139](https://redmine.famishare.jp/issues/265139)  
> Investigation `1.REQ`: REQ ngắn + Reference Documents → link **spec tính lương chi tiết**（BA tạo / gắn）.

**Tạm thời:** Skill **không** dịch nội dung sheet/spec tính lương chi tiết — BA dịch riêng. Phase sau mới bổ sung nếu BA yêu cầu.

---

## Phân loại ticket（2 hướng — chốt BA 2026-08-07）

### A. Phát triển tính lương **mới hoàn toàn**

**Dấu hiệu nhận diện（chốt BA 2026-08-07）:**

- Tiêu đề/Subject ticket có cụm **`給与連携開発`** → **~99% là Hướng A** (theo BA). Không phải 100% tuyệt đối — vẫn giữ bước xác nhận ở §C nếu nội dung Description mâu thuẫn với tiêu đề (vd. tiêu đề có 給与連携開発 nhưng Description lại mô tả sửa 1 cột cụ thể như Hướng B).

**REQ viết:**

- **Copy y hệt** Investigation [#265139](https://redmine.famishare.jp/issues/265139) — **3 dòng mô tả ngắn**, **không** khối `Hiện tại:` / `Update:` / bullet dài
- Chỉ đổi thông tin cần thiết: tên bệnh viện, prefix account master, label/link file spec
- Mẫu Description（giữ nguyên cấu trúc câu）:

```text
REQ1:
  <strong>AT0059 テンプレート (Template)</strong><br>
  Tạo sẵn cho bệnh viện {tên BV} 1 template month + 1 template day tính lương gồm đủ các cột theo file spec
REQ2:
  <strong>AT0060 テンプレート新規作成・編集 (Tạo mới/Chỉnh sửa template)</strong><br>
  Thêm các cột theo file spec để tạo template tính lương
REQ3:
  <strong>Account master</strong><br>
  Update prefix thành {PREFIX} cho account master của bệnh viện — 備考: Thông tin account master xem tại file spec
```

- **In đậm Sheet:** chỉ dòng tiêu đề màn (`<strong>` + `<br>`); phần mô tả xuống dòng dưới **không** `<strong>` — sync script `bold_runs()` chỉ bold đến `\n` đầu tiên
- **Preview Gate:** trước khi ghi/sync, gửi preview REQ cho BA OK（xem `SKILL.md` §BA Preview Gate）
- Reference Documents: **1 dòng** link spec tính lương（label kiểu `#276987_JP_AT0060_Tính lương …`）— giống #265139
- **Không** copy / dịch toàn bộ bảng cột tính lương vào REQ — chi tiết nằm ở file spec riêng
- `validate_requirements.py` **bỏ qua** kiểm tra `Hiện tại:`/`Update:` khi file có marker `<!-- Payroll nhánh: Hướng A -->` (hoặc cụm `Payroll nhánh: Hướng A` trong file — **không** dùng khối `## BA-ONLY`)

**Đầu file `requirements.md` (Hướng A):**

```markdown
# Requirements — Redmine #{id}

<!-- Payroll nhánh: Hướng A -->

## 1. Requirements
…
```

### B. **Sửa đổi / update spec** tính lương（ticket đã có phát triển mới từ trước）

> **Khác biệt cốt lõi với nhánh A — không được nhầm:** REQ nhánh này **phải đầy đủ thông tin**, giống ticket Dev thường. File spec tính lương chi tiết vẫn có thể update kèm và đính vào ticket, nhưng đó **không thay thế** việc `requirements.md` phải ghi đủ — không được để REQ sơ sài rồi trỏ hết sang file đính kèm.

**Dấu hiệu nhận diện（chốt BA 2026-08-07 — danh sách KHÔNG đảm bảo đầy đủ 100%, còn cụm gần tương tự khác）:**

- Tiêu đề/Subject có một trong các cụm: `給与連携開発修正`, `給与連携_修正`, `給与連携改修`, `給与連携開発_追加`, hoặc cụm cùng ý nghĩa（sửa/bổ sung/改修 gắn với 給与連携）.
- Thường **relates / là con của** ticket đã có `給与連携開発` (Epic/parent) — kiểm tra quan hệ ticket trên Redmine để củng cố thêm, không dùng thay thế việc đọc tiêu đề.
- Dự phòng khi tiêu đề không khớp danh sách trên: 補足 / 追加 / 修正 / bổ sung / sửa / 改修（trong ngữ cảnh payroll）; Description mô tả chi tiết mục nào sửa/bổ sung.

**Vì danh sách trên không đảm bảo đầy đủ:** gặp tiêu đề có vẻ liên quan 給与連携 nhưng **không** khớp rõ Hướng A hay danh sách Hướng B trên → xử lý như §C（không tự đoán, xác nhận BA trước khi gen REQ dài）.

**REQ viết:**

- REQ **cụ thể** theo từng mục trong Description（và slide/sheet BA chỉ định）— đủ để Dev/TE làm việc trực tiếp từ REQ, **không cần** mở file đính kèm mới hiểu được scope
- Vẫn có thể link spec chi tiết gốc để tham chiếu; phần đổi phải ghi rõ ngay trong Description REQ
- **Không** thay bằng overview-only dù ticket có "dính dáng" payroll — chỉ nhánh A mới overview-only

### C. Ưu tiên lời BA nói trực tiếp > heuristic đọc tiêu đề

**Chốt BA 2026-08-07:** heuristic §A/§B chỉ là **dự phòng** khi BA không nói rõ. Thứ tự ưu tiên:

```text
① BA đã nói rõ trong lệnh（vd. "Phân tích ticket #X — đây là ticket phát triển tính lương mới」)
   → dùng NGAY, không chạy heuristic tiêu đề
② BA không nói rõ → chạy heuristic §A / §B đọc tiêu đề
③ Heuristic không khớp rõ ràng cả hai (tiêu đề mơ hồ / mâu thuẫn Description) →
   DỪNG LẠI — hỏi BA xác nhận Hướng A hay B TRƯỚC khi viết REQ dài.
   Không tự đoán rồi viết REQ theo giả thuyết sai — payroll có chi phí sửa lại cao
   (REQ nhánh A và B khác hẳn cấu trúc, viết nhầm nhánh phải làm lại từ đầu）.
```

- Có thể 1 câu `2b` nếu cần khách JP làm rõ phạm vi.

---

## Output

| Artifact | |
| -------- | - |
| `requirements.md` | Overview（mới）hoặc chi tiết sửa（modify） |
| Reference | Link spec tính lương（BA） |
| Update SRS | Chỉ khi BA lệnh Merge/Update spec — sửa `docs/specs/at00xx.md` đúng item（không file delta） |

Q&A `2b`: dùng khi cần chốt nghiệp vụ tổng quan / rule đặc thù bệnh viện — không dump toàn bộ cột lương vào câu hỏi JP.
