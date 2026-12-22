# Kiểm thử Swag Labs – Nhóm 04

- **Môn học** · Kiểm thử phần mềm cơ bản, thứ Tư ca 3
- **Nhóm** · Fix đi Dev!
- **Đối tượng kiểm thử** · [Swag Labs](https://www.saucedemo.com/), website mô phỏng mua hàng

## Phạm vi và kết quả

Nhóm kiểm thử 6 chức năng: đăng nhập và đăng xuất, danh sách sản phẩm, chi tiết sản phẩm, sắp xếp, giỏ hàng và Checkout. Tài khoản `standard_user` dùng làm mốc đối chiếu. Các tài khoản demo khác được dùng theo dữ liệu của từng ca thủ công.

| Hạng mục | Kết quả |
| --- | --- |
| Kiểm thử thủ công | 108 ca: 88 Pass, 16 Fail, 4 Blocked, 0 Not run |
| Truy vết yêu cầu (RTM) | 43/43 yêu cầu có ca liên kết, đạt 100% bao phủ theo thiết kế |
| Kiểm thử đơn vị | 25 ca cho 3 hàm mô phỏng Checkout |
| Kiểm thử giao diện | 12 kịch bản Playwright. Lần chạy hồi quy trên máy đạt 12/12 ca trên Chromium |
| Báo cáo lỗi | 16 GitHub Issues, mỗi ca Fail tương ứng một báo cáo |

## Phân công

| Thành viên | Chức năng phụ trách | Phần kỹ thuật |
| --- | --- | --- |
| Lê Hoàng Huy | Đăng nhập và đăng xuất | EP/BVA cho Username và Password, phân tích `validate_checkout`, 5 unit test, 4 kịch bản UI, tổng hợp RTM, chuẩn bị Page Object dùng chung và cấu hình CI giao diện |
| Phan Lê Mỹ Huyền | Danh sách và chi tiết sản phẩm | Dữ liệu tham chiếu, rà báo cáo lỗi và minh chứng, 5 unit test cho `validate_checkout`, 4 kịch bản UI |
| Lê Thị Thanh Ngân | Sắp xếp sản phẩm | Bảng giá tham chiếu, 5 unit test cho `calculate_subtotal`, 4 kịch bản UI |
| Nguyễn Lê Thúy Oanh | Giỏ hàng | Bảng chuyển trạng thái, phân tích `calculate_subtotal`, 5 unit test cho hàm này |
| Trần Tâm | Checkout | EP/BVA cho First Name và Last Name, phân tích `calculate_total`, 5 unit test cho hàm này |

## Cấu trúc kho

| Vị trí | Nội dung |
| --- | --- |
| [`app/`](app/) | Ba hàm Python mô phỏng kiểm tra trường bắt buộc, tính tiền hàng và tính tổng Checkout |
| [`tests/unit/`](tests/unit/) | Các ca kiểm thử đơn vị bằng pytest |
| [`tests/ui/`](tests/ui/) | Kịch bản giao diện và Page Object bằng Playwright |
| [`tests/data/`](tests/data/) | CSV tên và giá sản phẩm dùng để đối chiếu |
| [`docs/`](docs/) | Kế hoạch kiểm thử và hồ sơ Excel của từng thành viên |
| [`.github/workflows/`](.github/workflows/) | Workflow chạy kiểm thử đơn vị và giao diện |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) | Mẫu báo cáo lỗi |

## Cách chạy kiểm thử

### 1. Kiểm thử thủ công

Mở hồ sơ Excel trong [`docs/`](docs/), chọn ca ở sheet `TestCase` rồi mở [Swag Labs](https://www.saucedemo.com/). Chuẩn bị tài khoản và trạng thái ban đầu theo ca. Sau khi chạy, ghi kết quả thực tế, trạng thái, môi trường và đường dẫn minh chứng.

### 2. Cài đặt để chạy tự động

Cần Git, Python **3.13** (phiên bản nhóm dùng trên máy) và kết nối Internet để tải thư viện, cài Chromium và truy cập Swag Labs. Chạy từ thư mục gốc của kho. Ví dụ dưới đây dùng PowerShell trên Windows.

```powershell
git clone https://github.com/K50-LeHoangHuy/KTPMCB_N4_SwagLabs.git
cd KTPMCB_N4_SwagLabs
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-ui.txt pytest-cov
.\.venv\Scripts\python.exe -m playwright install chromium
```

Trên Linux hoặc macOS, tạo môi trường bằng `python3.13 -m venv .venv` và dùng `./.venv/bin/python` thay cho `.\.venv\Scripts\python.exe` trong các lệnh. Trên Linux, nếu Chromium thiếu thư viện hệ thống, cài bằng `./.venv/bin/python -m playwright install --with-deps chromium`.

### 3. Chạy kiểm thử đơn vị

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit -v
```

Để đo độ bao phủ câu lệnh và nhánh rồi mở báo cáo `htmlcov/index.html`:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit --cov=app --cov-branch --cov-report=term-missing --cov-report=html
```

### 4. Chạy kiểm thử giao diện

Bộ UI dùng tài khoản demo `standard_user`. Nhập mật khẩu demo hiển thị trên trang đăng nhập Swag Labs khi PowerShell hỏi. Chạy các lệnh trong cùng cửa sổ PowerShell để biến môi trường được truyền cho pytest.

```powershell
$swagDemoCredential = Get-Credential -UserName 'standard_user' -Message 'Nhập mật khẩu demo Swag Labs'
$env:SWAG_USERNAME = 'standard_user'
$env:SWAG_PASSWORD = $swagDemoCredential.GetNetworkCredential().Password
.\.venv\Scripts\python.exe -m pytest tests/ui -v --browser chromium
```

Thêm `--headed` để thấy trình duyệt khi chạy demo. Trên Linux hoặc macOS, đặt `SWAG_USERNAME` và `SWAG_PASSWORD` trong môi trường của terminal trước khi chạy.

## GitHub Actions

Workflow hiện dùng Python **3.11**. Các lệnh cài đặt và chạy trên máy ở trên dùng Python **3.13**.

- [`ci.yml`](.github/workflows/ci.yml) chạy pytest cho bộ unit và đo độ bao phủ.
- [`ui.yml`](.github/workflows/ui.yml) chạy Playwright trên Chromium. Artifact `bao-cao-kiem-thu-ui` chứa báo cáo JUnit XML, ảnh và trace khi có lỗi.
- Workflow kích hoạt khi có push hoặc pull request theo cấu hình. Xem từng lượt chạy và tải báo cáo ở tab [Actions](https://github.com/K50-LeHoangHuy/KTPMCB_N4_SwagLabs/actions).
- CI đọc mật khẩu demo từ GitHub Actions Secret `SWAG_PASSWORD`. Giữ mật khẩu và khóa API trong biến môi trường hoặc GitHub Secrets. Bỏ các tệp cục bộ chứa thông tin đăng nhập khỏi commit.

## Báo cáo lỗi

Xem các báo cáo tại [GitHub Issues](https://github.com/K50-LeHoangHuy/KTPMCB_N4_SwagLabs/issues). Mỗi báo cáo ghi mã ca, môi trường, bước tái hiện, kết quả mong đợi, kết quả thực tế và minh chứng. Khi tạo issue, gắn nhãn mức độ nghiêm trọng (severity), ưu tiên (priority) và trạng thái. Khi có bản sửa trong kho, liên kết commit hoặc pull request với issue tương ứng, ví dụ `Fixes #22` nếu bản sửa xử lý đúng Issue #22.
