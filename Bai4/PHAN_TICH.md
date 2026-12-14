# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|| | | |
|1|List điểm dừng |In lộ trình theo thứ tự các phần tử  |List rỗng |
|2|List điểm dừng |Đã chèn vào vị trị <i> |Chèn ở 2 đầu, sai định dạng  |
|3|List điểm dừng |Đã xoá <tên> |Xoá ở 2 đầu, sai định dạng |
|4|List điểm dừng, vị trí index |Bắt đầu từ điểm có index(i), in số lần đổi chỗ |index nằm ngoài 1- độ dài của chuỗi |
|5|Lựa chọn 5 |Kết thúc |Nhập lựa chọn ngoài (1-5) |

## 2. Luồng chương trình

-Khởi tạo lộ trình bằng make_route() gồm 5 điểm dừng.

-Hiển thị menu chính và nhận lựa chọn từ người dùng.

-Kiểm tra lựa chọn:
CN1: Hiển thị lộ trình.
CN2: Nhập vị trí và tên điểm, kiểm tra hợp lệ, gọi insert_stop().
CN3: Kiểm tra lộ trình, nhập vị trí, gọi remove_stop().
CN4: Hiển thị menu phụ:
  Option1: Gọi reverse_route() để đảo ngược.
  Option2: Nhập k, gọi rotate_route() để xoay lộ trình.
CN5: Thoát chương trình.
Nhập sai: Thông báo lỗi và quay lại menu.
-Sau mỗi thao tác, hiển thị lại menu chính để tiếp tục.


## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn |1 |len(SAMPLE) - index + 1 |0 |O(n) |
| Xóa |1 |len(SAMPLE) - index |0 |O(n) |

## 4. Xoay bằng ba lần đảo

Xoay từ điểm index = 3

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu |["Nhà thờ Đức Bà", "Chợ Bến Thành", "Kho Quận 1", "Landmark 81", "Thảo Điền"] |
| Đảo đoạn sau |["Nhà thờ Đức Bà", "Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81"] |
| Đảo cả list |["Landmark 81","Thảo Điền","Kho Quận 1","Chợ Bến Thành","Nhà thờ Đức Bà"] |

Số lần đổi chỗ, bộ nhớ phụ:

Đảo đoạn đầu: 1
Đảo đoạn sau: 1
Đảo cả list : 2

Bộ nhớ phụ :O(1)