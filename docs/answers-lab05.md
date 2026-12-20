# Câu hỏi thảo luận — Lab 05

## 1. Vì sao ở Phần A chưa gắn tag `v1.1.0` ngay sau khi cắt nhánh `release/lab05`?
- Trong thực tế phát hành phần mềm, cắt nhánh `release/lab05` chỉ đánh dấu giai đoạn **đóng băng tính năng (feature freeze) / chuẩn bị kiểm thử ổn định (stabilization / RC)**, chưa phải sản phẩm đã bàn giao chính thức.
- Nếu phát hiện lỗi hoặc cần lan truyền hotfix (như lỗi `search_by_title` từ `v1.0.0`) trước khi công bố bản `1.1.0`, ta có thể bổ sung trực tiếp vào `release/lab05` qua PR rồi mới gắn **annotated tag `v1.1.0` bất biến** ở thời điểm phát hành chính thức, tránh phải xóa/dời tag đã công khai hoặc phải vội tăng lên `1.1.1`.

## 2. So sánh ưu và nhược điểm: `upstream first` vs `release first`

| Chiến lược | Ưu điểm | Nhược điểm |
|---|---|---|
| **`upstream first`** (sửa trên `master` trước -> `cherry-pick -x` sang `release/*`) | - Giảm tối đa nguy cơ **quên vá trên `master`** (không xảy ra lỗi tái xuất hiện — *regression* — ở phiên bản kế tiếp).<br>- Tận dụng bộ test và CI mới nhất trên `master`. | - Nếu mã trên `master` đã refactor khác nhiều so với bản cũ, việc backport (`cherry-pick`) về `release/*` dễ phát sinh xung đột và tốn thời gian khi đang cần vá khẩn cấp cho production. |
| **`release first`** (sửa trên `release/*` trước -> `cherry-pick -x` về `master` và các `release/*` khác) | - **Ra bản vá cho người dùng production nhanh nhất** (tái hiện và kiểm chứng trực tiếp trên đúng môi trường bản đang chạy, ví dụ `v1.0.0` -> `v1.0.1`). | - Có rủi ro **quên lan truyền** về `master` hoặc nhánh phát hành mới hơn (như `release/lab05`), khiến lỗi quay lại ở bản sau nếu không có quy trình kiểm toán chặt chẽ. |

## 3. Nếu quên lan truyền bản vá sang `release/lab05`, lệnh nào ở Phần F sẽ phát hiện ra?
Có **2 lệnh kiểm toán ở Phần F** lập tức phát hiện ra:
1. **`git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"`**: Chỉ hiện **1 bản** cherry-pick (trên `master`) thay vì đủ **2 bản** (`master` và `release/lab05`).
2. **Vòng lặp kiểm thử trên `v1.0.1`, `v1.1.0`, `master`**: Khi chạy tìm kiếm `'lion'` trên `v1.1.0` (được gắn trên `release/lab05`), kết quả sẽ in **`0`** (trả về `[]`) thay vì **`1`**.
- Ngoài ra, có thể kiểm tra trực tiếp bằng `git cherry -v origin/release/lab05 origin/release/lab04`: nếu commit sửa lỗi mang dấu **`+`** (thay vì **`-`**), chứng tỏ `release/lab05` chưa có bản vá đó.
