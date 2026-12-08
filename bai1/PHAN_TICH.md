# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không cần nhập dữ liệu| In từng đơn theo số thứ tự, mã đơn, tên khách hàng, tên quận, tiền thu hộ  | Không có bẫy dữ liệu(nếu ko có đơn hàng in ra danh sách rỗng) |
| 2 | int, string | <br>Chuẩn hóa dữ liệu(In hoa, bỏ khoảng trắng hai đầu),<br>Kiểm tra mã đơn hàng đã tồn tại chưa.<br>Nếu chưa thì thêm vào cuối danh sách và in <br>`đã thêm đơn <mã>. Hiện có <n> đơn` | khi trùng mã đơn hàng in ra `Không thể thêm đơn hàng do mã <mã> đã tồn tại` |
| 3 | string | Kiểm tra mã, nếu tìm thấy thì in ra thông tin đơn hàng đó | Nếu không tìm thấy thì in ra thông báo  `Không tìm thấy đơn <mã>` |
| 4 | string | Kiểm tra tên quận người dùng nhập, nếu tìm thấy thì tính tổng số đơn hàng trong quận đó | in `Trong <tên quận> có <n> đơn hàng.` |
| Menu | int (1 - 5) | Hiển thị chức năng tương ứng với dữ liệu người dùng nhập | Nếu người dùng nhập sai thì in `Vui lòng chọn chức năng từ 1-5` và cho người dùng nhập lại |

## 2. Luồng chương trình
Khởi tạo danh sách 5 đơn hàng mẫu từ hàm make_orders()
Gọi chương trình 
Gọi menu
- Nếu chọn 1 => goị chương trình 1
- Nếu chọn 2 => gọi chương trình 2
- Nếu chọn 3 => gọi chương trình 3
- Nếu chọn 4 => gọi chương trình 4
- Nếu chọn 5 => thoát chương trình
- Nếu lựa chọn khác 1-5 in `Vui lòng chọn chức năng từ 1-5` và cho người dùng nhập lại
## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 lần  | 1 |
| Mã ở cuối | 5 lần  | n |
| Mã không có | 5 lần | n |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1 — Xem danh sách đơn và tổng tiền thu hộ | `O(n)` | Phải duyệt qua toàn bộ `n` đơn trong danh sách để in từng đơn và cộng dồn tiền thu hộ. |
| 2 — Thêm đơn mới | `O(n)` | khi thêm vào cuối danh sách (`O(1)`), phải duyệt danh sách để kiểm tra trùng mã đơn (xấu nhất duyệt cả `n` đơn). |
| 3 — Tra cứu đơn theo mã | `O(n)` | Tìm kiếm tuyến tính từ đầu danh sách; `O(1)` nếu mã ở đầu, mất `n` lần so sánh nếu ở cuối hoặc không có. |
| 4 — Đếm đơn theo quận | `O(n)` | Phải duyệt qua cả `n` đơn để kiểm tra tên quận của từng đơn và tăng biến đếm. |
