# Câu hỏi thảo luận — Lab 04

## 1. Vì sao chuẩn bị phát hành (`__version__`, `CHANGELOG.md`) trên `master` trước chứ không sửa trên nhánh `release/*`?
- Trong Release Flow, nhánh `release/*` **không bao giờ merge ngược vào `master`**. Nếu cập nhật `CHANGELOG.md` hay thông tin phiên bản trên `release/lab04`, nhánh `master` sẽ thiếu lịch sử phát hành đó và phải sao chép thủ công lại.
- Chuẩn bị trên `master` (qua nhánh `topic/prepare-release-1.0.0` và PR) đảm bảo `master` luôn là nguồn sự thật duy nhất (*single source of truth*), sau đó chỉ việc cắt `release/lab04` từ đúng commit đã ổn định và gắn tag.

## 2. Vì sao nhánh `release/*` KHÔNG được merge ngược vào `master`?
- Nhánh `release/*` có thể chứa các commit đặc thù của dòng bảo trì đó (ví dụ: bump version `1.0.1`, cấu hình phát hành riêng cho dòng `1.0.x`) mà nếu merge ngược sẽ làm sai lệch phiên bản đang phát triển (ví dụ `1.1.0` hoặc `2.0.0`) hoặc gây xung đột không cần thiết trên `master`.
- Khi cần đưa một bản vá (hotfix) từ `release/*` về `master` (hoặc ngược lại), Release Flow dùng **`git cherry-pick -x`** chỉ chọn đúng commit sửa lỗi + test, giúp kiểm soát chặt chẽ thay đổi và giữ lịch sử sạch.

## 3. So sánh Release Flow với GitFlow

| Tiêu chí | Release Flow | GitFlow |
|---|---|---|
| Số nhánh tồn tại lâu dài | **1 nhánh chính** (`master`/`main`) | **2 nhánh dài hạn** (`main` + `develop`) |
| Cách phát hành | Cắt `release/*` từ `master` khi sẵn sàng; **không merge ngược** | Cắt `release/*` từ `develop`, sau đó merge vào cả `main` và `develop` |
| Xử lý hotfix | Sửa trên `release/*` (hoặc `master`) rồi `cherry-pick -x` sang nhánh còn lại | Cắt `hotfix/*` từ `main` rồi merge ngược vào cả `main` và `develop` |
| Độ phức tạp & tốc độ CI/CD | Đơn giản, lịch sử gọn, phù hợp tích hợp/phát hành liên tục | Phức tạp hơn, nhiều merge ngược dễ phát sinh xung đột |

## 4. Vì sao lên phiên bản `1.0.0` chứ không phải `0.4.0`?
- Theo chuẩn **Semantic Versioning (SemVer `MAJOR.MINOR.PATCH`)**, các phiên bản `0.y.z` (`v0.1.0`, `v0.2.0`, `v0.3.0`) biểu thị giai đoạn phát triển ban đầu (*initial development*), nơi API và cấu trúc có thể thay đổi chưa ổn định.
- Mốc **`1.0.0`** đánh dấu **phiên bản chính thức đầu tiên (first stable public release)** khi các tính năng cốt lõi của AIMS-mini (quản lý giỏ hàng, in giỏ hàng, tìm kiếm, chiết khấu, unit tests và quy trình SCM) đã hoàn thiện và sẵn sàng cam kết tương thích API cho người dùng.
