# Ví dụ rút gọn — Bug `1.VN_Report`（backup `bug-report.md`）

> **Chỉ tham khảo format.** Không `**` markdown trên Sheet; mỗi ý thông tin **một hàng** (không dồn nhiều ý bằng `\n` trong một ô); 1.1 = sự kiện; 1.2 = phạm vi (bệnh viện / officeId nếu có); không thuật ngữ nội bộ skill.

## 1.1 発生事象 | Sự kiện xảy ra

Tại màn AT0049 — chức năng import CSV hàng loạt:

Khi import file CSV >10 user, hệ thống hiển thị lỗi popup 「職員コードを入力してください」 — dù cột Employee code trong file đã điền đúng dạng số.

Encoding file: Shift-JIS.

## 1.2 影響範囲 | Phạm vi tác động

Màn hình / chức năng: AT0049 — import CSV cấp quỹ nghỉ hàng loạt.

Phạm vi bệnh viện: 1 bệnh viện đang báo cáo (officeId=…）— chưa xác nhận lan sang bệnh viện khác.

Ảnh hưởng nghiệp vụ: Không import hàng loạt được khi file >10 dòng user.

## 2. 暫定対処 | Biện pháp tạm thời

Tạm thời: chia nhỏ file CSV, mỗi lần import ≤10 user.

**Mode A không auto điền mục 3.x / 4** — chờ Dev/TE/BA sau điều tra.
