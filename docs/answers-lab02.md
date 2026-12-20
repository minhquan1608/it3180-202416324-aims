# Câu hỏi thảo luận — Lab 02

## 1. Vì sao phải đồng bộ `master` trước khi mở Pull Request?
- **Phát hiện và giải quyết xung đột (merge conflict) sớm ở máy cục bộ:** Trong lúc ta phát triển trên nhánh riêng, đồng đội có thể đã merge các thay đổi mới vào `master`. Đồng bộ (`git fetch origin && git merge origin/master`) giúp ta tự xử lý xung đột ngay trên nhánh của mình thay vì đẩy gánh nặng cho người review hoặc làm hỏng PR.
- **Kiểm thử trên trạng thái tích hợp mới nhất:** Đảm bảo mã nguồn mới tương thích với những thay đổi vừa vào `master` (không xảy ra lỗi tích hợp ngầm ngay cả khi Git không báo xung đột văn bản).

## 2. Khi nào KHÔNG được dùng `git rebase`?
- **Tuyệt đối không rebase các nhánh chung/đã công khai (shared/public branches)** như `master`, `release/*`, hoặc bất kỳ nhánh nào đã push lên remote và có người khác đang dựa vào để làm việc (nguyên tắc *Golden Rule of Rebasing*).
- **Lý do:** `rebase` viết lại lịch sử commit (tạo ra các SHA mới). Nếu viết lại lịch sử của nhánh chung, kho cục bộ của các thành viên khác sẽ bị phân nhánh lệch pha với remote, buộc phải `force push` (`--force`), dễ gây trùng lặp commit hoặc mất dữ liệu của đồng đội.

## 3. Nhánh `feature/*` khác nhánh `topic/*` ra sao trong Release Flow?
- **`feature/*`**: Dành cho việc phát triển một **tính năng chức năng (functional feature)** mới hoặc mở rộng hành vi của phần mềm hướng tới người dùng cuối (ví dụ: `feature/cart-print`, `feature/search-by-title`).
- **`topic/*`**: Dành cho các **nhiệm vụ kỹ thuật, tài liệu, cấu hình, nghiên cứu hoặc chuẩn bị quy trình** không phải là tính năng nghiệp vụ trực tiếp của sản phẩm (ví dụ: `topic/pr-template`, `topic/use-case-diagram`, `topic/prepare-release-1.0.0`, `topic/ci-unit-tests`).
- Cả hai đều là nhánh ngắn hạn (short-lived) cắt từ `master`, tích hợp lại vào `master` qua Pull Request và bị xóa sau khi merge.
