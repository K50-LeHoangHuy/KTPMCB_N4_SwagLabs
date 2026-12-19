# Kiểm thử Swag Labs – Nhóm 04

- Môn học: Kiểm thử phần mềm cơ bản – Thứ 4, ca 3
- Nhóm: Fix đi Dev!
- Website kiểm thử: https://www.saucedemo.com

## Phạm vi kiểm thử

Nhóm kiểm tra 6 chức năng: đăng nhập và đăng xuất, danh sách sản phẩm,
chi tiết sản phẩm, sắp xếp sản phẩm, giỏ hàng và Checkout.

Nhóm dự kiến thiết kế tối thiểu 100 ca thủ công và phấn đấu bao phủ
từ 90% yêu cầu chi tiết trong RTM. Phần tự động gồm 25 unit test
cho 3 hàm mô phỏng và 12 kịch bản giao diện.

## Phân công

| Thành viên | Chức năng phụ trách | Phần kỹ thuật |
| --- | --- | --- |
| Lê Hoàng Huy | Đăng nhập, đăng xuất | Bảng quyết định đăng nhập, phân tích hộp trắng `validate_checkout`, 5 unit test và 2 kịch bản UI |
| Phan Lê Mỹ Huyền | Danh sách và chi tiết sản phẩm | Dữ liệu tham chiếu, rà báo cáo lỗi, 5 unit test cho `validate_checkout` và 2 kịch bản UI |
| Lê Thị Thanh Ngân | Sắp xếp sản phẩm | 5 unit test cho `calculate_subtotal` và 2 kịch bản UI |
| Nguyễn Lê Thúy Oanh | Giỏ hàng | Bảng chuyển trạng thái, phân tích hộp trắng `calculate_subtotal`, 5 unit test và 3 kịch bản UI |
| Trần Tâm | Checkout | Phân tích hộp trắng `calculate_total`, 5 unit test, 3 kịch bản UI và tổng hợp kết quả CI |

## Tài liệu và mã kiểm thử

- [`docs/`](docs/) lưu kế hoạch kiểm thử. Nhóm sẽ bổ sung hồ sơ Excel và báo cáo.
- [`tests/`](tests/) dùng để lưu unit test, kịch bản giao diện và dữ liệu kiểm thử.
- [`.github/`](.github/) dùng cho workflow CI và mẫu báo lỗi.

## Cách chạy kiểm thử

- **Thủ công:** Mở Swag Labs, chọn ca trong hồ sơ Excel, làm theo các bước
  và ghi kết quả thực tế vào TestCase.
- **Tự động:** Nhóm dự kiến dùng Python, pytest và Playwright. Hướng dẫn cài đặt
  và lệnh chạy sẽ được cập nhật khi bộ kiểm thử tự động sẵn sàng.

Lỗi xác nhận được sẽ ghi ở mục **Issues**, kèm mã ca, bước tái hiện,
kết quả mong đợi, kết quả thực tế và minh chứng.
