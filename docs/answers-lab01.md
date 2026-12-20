# Câu hỏi thảo luận — Lab 01

## 1. Cấu hình `--global` lưu ở đâu và khác gì `--local`?
- **`--global`** lưu tại tệp cấu hình cấp người dùng (`~/.gitconfig`, trên Windows là `C:\Users\<user>\.gitconfig`), áp dụng cho mọi repository của tài khoản hệ điều hành hiện tại.
- **`--local`** lưu tại tệp `.git/config` bên trong một repository cụ thể, chỉ áp dụng cho repository đó và **ghi đè** cấu hình `--global` (và `--system`) khi có khóa trùng tên. Ví dụ: dùng email cá nhân ở `--global`, nhưng đặt email công việc/trường học ở `--local` cho một dự án riêng.

## 2. Vì sao nên dùng `git mv` thay vì copy/xóa thủ công?
- `git mv <old> <new>` thực hiện nguyên tử việc di chuyển tệp trong thư mục làm việc đồng thời cập nhật ngay vào Staging Area (Index), tương đương `mv` + `git rm <old>` + `git add <new>`.
- Khi kết hợp với cơ chế phát hiện đổi tên theo độ tương đồng nội dung của Git, trạng thái hiện rõ là `renamed` thay vì xóa tệp cũ và thêm tệp mới rời rạc, giúp đồng đội review trên Pull Request dễ dàng và bảo toàn khả năng truy vết lịch sử tệp (`git log --follow`).

## 3. Nhánh `release/lab01` có phải là một baseline không?
- **Có.** Trong Quản lý cấu hình phần mềm (SCM), *baseline* là một tập hợp các hạng mục cấu hình (configuration items) tại một mốc thời gian đã được kiểm tra, phê duyệt và đóng băng để làm cơ sở tham chiếu cho phát triển tiếp theo hoặc kiểm toán.
- `release/lab01` được cắt từ trạng thái ổn định, đã kiểm thử của `master` sau khi hoàn thành toàn bộ yêu cầu Lab 01, đánh dấu mốc phát hành ổn định của giai đoạn 1.

## 4. Vì sao không nên commit trực tiếp lên `master` ngay cả khi làm một mình?
- **Giữ `master` luôn ở trạng thái ổn định, có thể triển khai bất cứ lúc nào** (nguyên tắc cốt lõi của Release Flow / trunk-based development).
- **Tạo thói quen tự rà soát (self-review):** Pull Request hiển thị toàn bộ diff tập trung, giúp phát hiện sớm lỗi logic, file thừa hoặc sai chuẩn commit trước khi tích hợp.
- **Tích hợp kiểm thử tự động (CI) & truy vết:** PR lưu lại ngữ cảnh thay đổi (mục đích, cách kiểm thử, liên kết Issue) và kích hoạt các kiểm tra tự động trước khi gộp, giảm rủi ro làm hỏng nhánh chính.
