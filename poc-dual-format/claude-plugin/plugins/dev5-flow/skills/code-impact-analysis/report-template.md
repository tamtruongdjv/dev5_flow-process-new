# {Title — ngắn gọn, ví dụ: Job106 ● Cập nhật logic cấp từ năm thứ 7}

| Mục | Nội dung |
|-----|----------|
| Ticket | #257031 |
| Screen / Module | AT0074 / {module} |
| Repo chính | service-batch, service-attendance, … |
| Loại thay đổi | proto \| lib \| service \| api \| data \| config \| job |
| Risk | Low \| Medium \| High \| Critical |
| Ngày phân tích | YYYY-MM-DD |
| Branch | #257031-dev-jackfruit hoặc — |

---

## Bối cảnh

{Entry point chính — class/job/RPC — và luồng nghiệp vụ liên quan. Dùng markdown link tới file trong repo.}

{Class chính} ([File.java](path/to/File.java)) {mô tả vai trò}. Logic liên quan nằm tại:

- [ServiceA](path) — {vai trò}
- [ServiceB](path) — {vai trò}

---

## Phạm vi đã xác nhận

{In-scope / out-of-scope rõ ràng. Ví dụ: Chỉ DAY/MONTH; YearGrantTypeService không sửa.}

---

## Luồng xử lý hiện tại

```mermaid
flowchart TD
    Entry[EntryPoint] --> Service[ServiceClass]
    Service --> SubA[SubComponentA]
    Service --> SubB[SubComponentB]
    SubA --> Core[CoreMethod]
    SubB --> Core
    Core --> Output[Output / side effect]
```

*(Bỏ section nếu không cần diagram — ghi luồng text bullet thay thế.)*

---

## Logic hiện tại vs spec mới

{Mô tả method/field/RPC hiện tại — trích code hoặc cite `file:line`.}

```java
// Logic hiện tại (trích ngắn)
if (condition) {
    // ...
}
```

| Tham niên / Tình huống | Hiện tại | Spec mới |
|------------------------|----------|----------|
| {case A} | {behavior} | {behavior} |
| {case B} | {behavior} | {behavior} |

**Case 1 (giữ nguyên):** {mô tả}

**Case 2 (thay đổi lần này):** {mô tả}

---

## Giải pháp đề xuất

{Sửa ở đâu, thay đổi gì — chưa implement trừ khi user approve.}

```java
// Pseudo-code
if (adjacentIndex == lastIndex) {
    // Case 1: ...
    // Case 2: ...
}
```

**Lưu ý thiết kế:**

1. {rule 1}
2. {rule 2}
3. Cập nhật comment tiếng Việt/Nhật trong method nếu đổi business logic

---

## File cần sửa

| File | Thay đổi |
|------|----------|
| [GrantTypeService.java](path) | Sửa `findInGrantedDayInfos` — logic beyond-max |
| [GrantTypeServiceTest.java](path) | Thêm unit test case 2 + regression case 1 |

---

## Unit tests cần thêm

Trong `{TestClass}`, tạo helper/fixture nếu cần:

- **Regression Case 1:** {scenario} → {expected}
- **New Case 2 DAY:** {scenario} → {expected}
- **New Case 2 MONTH:** {scenario} → {expected}
- **Edge:** {scenario} → {expected}

---

## Không cần sửa

- `{Component}` — {lý do ngoài phạm vi}
- `{Service}` — chỉ lưu/hiển thị setting, không tính toán
- K8s cronjob config — không đổi schedule

*(Ghi "Không có" nếu mọi dependency đều cần sửa.)*

---

## 3. Phạm vi ảnh hưởng

*(Mapping sheet **3.DEV** §3 — tóm tắt cho dev/QA paste vào Excel.)*

### API bị ảnh hưởng

*Liệt kê API bị ảnh hưởng do sửa function/logic dùng chung (nếu có).*

| Type | API (endpoint) | 備考/Ghi chú |
|------|----------------|--------------|
| — | — | Không có REST API thay đổi |

### Chức năng liên quan

*Liệt kê chức năng bị ảnh hưởng sau khi coding.*

| Chức năng | Ghi chú test |
|-----------|--------------|
| Cấp phép tự động DAY/MONTH | Chỉ test lại pattern A & B, không test lại toàn bộ logic |

### Job / Batch / Recovery

| JobType | JobName | Logic |
|---------|---------|-------|
| Batch | Job106 | Cập nhật logic cấp từ năm thứ 7 |

### DB / Collection

| Collection | Ghi chú |
|------------|---------|
| — | Không đổi schema |

---

*Template: 【Investigation】xlsx — sheet **Điều tra** (nội dung chính) + **3.DEV** §3 (phạm vi ảnh hưởng). Ticket mẫu: #257031 AT0074.*
