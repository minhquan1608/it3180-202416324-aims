# Câu hỏi thảo luận — Lab 03

## 1. Merge base là gì?
- **Merge base** là **tổ tiên chung gần nhất (Lowest Common Ancestor — LCA)** trong đồ thị lịch sử commit giữa hai nhánh đang được gộp (có thể xem bằng `git merge-base <branchA> <branchB>`).
- Trong cơ chế **gộp 3 chiều (3-way merge)**, Git so sánh đồng thời 3 bản: **merge base (B)**, **nhánh hiện tại (ours)** và **nhánh được gộp (theirs)**:
  - Nếu một vùng chỉ thay đổi ở một bên so với B, Git tự động lấy thay đổi đó.
  - Nếu **cả hai bên đều sửa cùng một vùng khác nhau so với B**, Git không thể tự suy đoán ý đồ nên báo **merge conflict** (kèm các dấu `<<<<<<<`, `=======`, `>>>>>>>`) để lập trình viên giải quyết thủ công.

## 2. Vì sao trên `master` và `release/*` phải dùng `git revert` thay vì `git reset`?
- **`git reset`** di chuyển con trỏ nhánh lùi về quá khứ, tức là **xóa/viết lại lịch sử commit**. Trên nhánh chung đã push (và được bảo vệ bởi Branch Protection), `reset` đòi hỏi `git push --force` (bị chặn trên nhánh bảo vệ), làm lệch lịch sử của tất cả đồng đội, dễ mất dữ liệu và phá vỡ tính truy vết (auditability) trong Quản lý cấu hình phần mềm.
- **`git revert`** tạo ra một **commit mới** chứa các thay đổi đảo ngược commit cũ mà vẫn **giữ nguyên toàn bộ lịch sử** phía trước:
  - Không cần force push, đi qua được Pull Request và review bình thường.
  - Bảo toàn dấu vết kiểm toán (biết rõ tính năng nào đã từng đưa vào và khi nào/tại sao bị hoàn tác).
  - Với merge commit, dùng `git revert -m 1 <SHA>` để chỉ rõ giữ nhánh chính (parent 1) và đảo ngược phần thay đổi đến từ nhánh phụ (parent 2).
