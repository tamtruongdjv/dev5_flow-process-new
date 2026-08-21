# Ví dụ tham khảo *(không bắt buộc mỗi lần GenSpec)*

> **Khi đọc:** khi bí cách viết format. **Không** bắt buộc copy nguyên mẫu.
> **Golden** dưới đây minh họa **một vùng đầy đủ** (nhóm A + 2 item + option bullet + MSG), tự chứa trong skill — không cần mở spec dự án khác để hiểu format.

Bảng dưới đối chiếu **nhu cầu format** với đoạn ví dụ tương ứng ngay trong file này (không phụ thuộc spec `at00xx.md` cụ thể nào của dự án):

| Nhu cầu | Xem ở mục nào trong file này |
| ------- | ----------------------------- |
| Item + nhiều MSG gắn 1 vùng filter | § "Golden — vùng A. Bộ lọc" + § "MSG gắn vùng trên" |
| Option liệt kê nhiều lựa chọn (bullet `&nbsp;&nbsp;•`) | § "Golden — vùng A. Bộ lọc" (item A.1/A.2) |
| List / 2 mã MH cùng UI | § "Nhánh hai mã MH (mermaid rút gọn)" |

Nếu dự án bạn đã có sẵn spec `docs/specs/at00xx.md` khác đúng pattern cần tra, vẫn có thể mở tham khảo thêm — nhưng golden example trong file này luôn đủ để bắt đầu, không bắt buộc phải có sẵn dự án khác.

Thead 1.2.3: `# | Item | Item name | Type | Mandatory | Default | Description`  
(Validator chấp nhận alias VN: Tên trên màn hình / Ý nghĩa / Bắt buộc.)

---

## Golden — vùng A. Bộ lọc (một nhóm trong bảng 1.2.3)

> Pattern: tiêu đề nhóm `colspan="7"` → từng item; option mỗi dòng `&nbsp;&nbsp;•`; không prose trước bảng.

```html
<table>
  <thead>
    <tr>
      <th>#</th>
      <th>Item</th>
      <th>Item name</th>
      <th>Type</th>
      <th>Mandatory</th>
      <th>Default</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
<tr>
  <td colspan="7"><strong>A. Bộ lọc</strong></td>
</tr>
    <tr>
      <td>A.1</td>
      <td>休暇タイプを選択</td>
      <td>Lọc theo nguồn trừ quỹ / Dayoff type</td>
      <td>Danh sách chọn</td>
      <td>No</td>
      <td>すべて (Tất cả)</td>
      <td>
        <strong>Mục đích:</strong><br>
        • Lọc bản ghi lịch sử theo nguồn trừ quỹ / Dayoff type.<br><br>
        <strong>Hiển thị:</strong><br>
        • Label: <code>休暇タイプを選択</code> (Chọn loại quỹ nghỉ).<br>
        • Option:<br>
        &nbsp;&nbsp;• <code>すべて</code> (Tất cả)<br>
        &nbsp;&nbsp;• <code>個別で付与した日数</code> (Số ngày cấp riêng)<br>
        &nbsp;&nbsp;• <code>有給休暇</code> (Nghỉ phép năm)<br><br>
        <strong>Nghiệp vụ:</strong><br>
        • Đổi lựa chọn → reload bảng; về trang 1.<br>
        • <code>すべて</code> (Tất cả) = không lọc theo nguồn trừ quỹ / Dayoff type.
      </td>
    </tr>
    <tr>
      <td>A.2</td>
      <td>期間を選択</td>
      <td>Chọn loại ngày để filter dải ngày</td>
      <td>Danh sách chọn</td>
      <td>No</td>
      <td>すべて (Tất cả)</td>
      <td>
        <strong>Mục đích:</strong><br>
        • Chọn loại ngày nào sẽ cho phép filter dải ngày theo loại ngày đó.<br><br>
        <strong>Hiển thị:</strong><br>
        • Label: <code>期間を選択</code> (Chọn loại ngày).<br>
        • Option:<br>
        &nbsp;&nbsp;• <code>すべて</code> (Tất cả)<br>
        &nbsp;&nbsp;• <code>該当日</code> (Target date)<br>
        &nbsp;&nbsp;• <code>申請日</code> (Ngày gửi request)<br><br>
        <strong>Nghiệp vụ:</strong><br>
        • Chọn <code>すべて</code> (Tất cả) → Disable dải ngày (A.3) và xóa giá trị đã nhập.<br>
        • Các lựa chọn khác → Enable dải ngày (A.3); đổi lựa chọn → reload bảng.
      </td>
    </tr>
    <tr>
      <td>A.3</td>
      <td>Dải ngày (開始〜終了)</td>
      <td>Lọc dải ngày theo loại ngày đã chọn</td>
      <td>Date × 2</td>
      <td>No</td>
      <td>blank</td>
      <td>
        <strong>Mục đích:</strong><br>
        • Filter danh sách theo dải ngày của loại ngày đã chọn ở A.2.<br><br>
        <strong>Hiển thị:</strong><br>
        • Hai ô tạo thành dải ngày, ngăn bằng <code>〜</code>.<br>
        • Disable theo rule A.2.<br><br>
        <strong>Nghiệp vụ:</strong><br>
        • Khi ngày bắt đầu ≤ ngày kết thúc (hoặc một trong hai ô còn blank) → đổi ngày sẽ reload bảng.<br><br>
        <strong>Validate:</strong><br>
        • Cả hai ô có giá trị và ngày bắt đầu &gt; ngày kết thúc → inline message (xem <a href="#124-message--popup">1.2.4</a>).
      </td>
    </tr>
  </tbody>
</table>
```

---

## MSG gắn vùng trên (1.2.4 — đủ 5 cột)

```html
<table>
  <thead>
    <tr>
      <th>#</th>
      <th>Loại</th>
      <th>Điều kiện</th>
      <th>Message (JP) (VN)</th>
      <th>Trạng thái tiếp theo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>M.1</td>
      <td>Inline message</td>
      <td>Dải ngày: cả hai ô có giá trị và ngày bắt đầu &gt; ngày kết thúc</td>
      <td><code>終了日は開始日より過去には指定できません</code> (Không được chọn ngày kết thúc trước ngày bắt đầu.)</td>
      <td>Giữ nguyên MH; không tải lại danh sách</td>
    </tr>
  </tbody>
</table>
```

Loại MSG chỉ dùng: **inline message** / **confirm popup** / **error popup** / **toast message**.

---

## Nhánh hai mã MH (mermaid rút gọn)

```mermaid
flowchart LR
  A["AT0049"] -->|休暇履歴| B["AT0051B"]
  C["AT0049B"] -->|休暇履歴| D["AT0051"]
```

Kèm bảng so sánh nguồn vào / quyền trong §1.1.

---

## Thead 7 cột (copy khi tạo bảng mới)

```html
<thead>
  <tr>
    <th>#</th>
    <th>Item</th>
    <th>Item name</th>
    <th>Type</th>
    <th>Mandatory</th>
    <th>Default</th>
    <th>Description</th>
  </tr>
</thead>
```

Request type thường gặp: 休暇=Nghỉ, 残業=OT, 研鑽=research, 当直=Trực, 休日出勤=Đi làm ngày nghỉ, 事前残業=Pre-OT, その他=Other, 手当=Phụ cấp — chi tiết [`writing-rules.md`](writing-rules.md).
