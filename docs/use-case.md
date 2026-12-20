# Đặc tả Use Case — AIMS-mini

## 1. Sơ đồ Use Case

```mermaid
flowchart LR
    Customer((Khách hàng))

    subgraph AIMS["Hệ thống AIMS-mini"]
        UC1["Thêm DVD vào giỏ hàng"]
        UC2["Xóa DVD khỏi giỏ hàng"]
        UC3["Xem chi tiết giỏ hàng & tổng tiền"]
        UC4["Tìm kiếm DVD theo tiêu đề"]
    end

    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
```

## 2. Tác nhân (Actor)
- **Khách hàng (Customer):** Người sử dụng ứng dụng để chọn mua, quản lý giỏ hàng và tra cứu đĩa DVD.

## 3. Luồng chính các Use Case

| Mã UC | Tên Use Case | Luồng chính |
|---|---|---|
| UC-01 | Thêm DVD vào giỏ hàng | Khách hàng chọn DVD -> hệ thống kiểm tra giới hạn `MAX_NUMBERS_ORDERED = 20` -> thêm vào `Cart.items` và in thông báo. |
| UC-02 | Xóa DVD khỏi giỏ hàng | Khách hàng yêu cầu xóa DVD -> hệ thống kiểm tra sự tồn tại trong `Cart.items` -> loại bỏ và thông báo kết quả. |
| UC-03 | Xem chi tiết giỏ hàng | Hệ thống gọi `Cart.print_cart()` hiển thị từng DVD và `total_cost()`; nếu giỏ trống thì in `The cart is empty`. |
| UC-04 | Tìm kiếm DVD theo tiêu đề | Khách hàng nhập từ khóa -> hệ thống gọi `search_by_title(items, keyword)` trả về danh sách DVD khớp tiêu đề. |
