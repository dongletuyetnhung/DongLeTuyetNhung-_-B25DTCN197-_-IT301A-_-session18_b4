
# PHÂN TÍCH VÀ THIẾT KẾ - VIETJET BOARDING CLI

## 1. Phân tích Input / Output

### Chức năng 1: Xem thứ tự lên máy bay

- Input: Người dùng chọn chức năng 1.
- Xử lý: Tạo bản sao danh sách hành khách và sắp xếp bằng Insertion Sort.
- Output:
  - Nếu còn khách: In danh sách theo thứ tự ưu tiên.
  - Nếu không còn khách: In `Không còn khách chờ`.
- Trường hợp đặc biệt: Không thay đổi danh sách check-in ban đầu.

### Chức năng 2: Check-in hành khách

Input gồm:
- Mã vé: VJ và 4 chữ số.
- Nhóm: Hỗ trợ đặc biệt, SkyBoss hoặc Thường.
- Ghế: Hàng từ 1 đến 40 và chữ từ A đến F.

Xử lý:
1. Xóa khoảng trắng đầu và cuối, chuyển mã vé thành chữ hoa.
2. Kiểm tra định dạng mã vé.
3. Kiểm tra mã vé đã tồn tại hay chưa.
4. Kiểm tra nhóm và chuẩn hóa tên nhóm.
5. Kiểm tra ghế và chuẩn hóa ghế.
6. Kiểm tra ghế đã có người hay chưa.
7. Nếu hợp lệ, thêm hành khách vào danh sách.

Output:
- Thành công: `Đã check-in VJxxxx`.
- Thất bại: In thông báo lỗi tương ứng.

Các trường hợp bẫy:
- `vj1007` được chuẩn hóa thành `VJ1007`.
- `thường` được chuẩn hóa thành `Thường`.
- `25d` được chuẩn hóa thành `25D`.
- Mã vé trùng: Báo `Hành khách đã check-in: <mã>`.
- Nhóm sai: Báo `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`.
- Ghế sai: Báo `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`.
- Ghế trùng: Báo `Ghế <ghế> đã có người`.

### Chức năng 3: Mời khách lên máy bay

- Input: Số khách cần mời k.
- Xử lý:
  1. Chuyển dữ liệu nhập thành số nguyên.
  2. Kiểm tra k phải từ 1 đến số khách đang chờ.
  3. Tạo bản sao đã sắp xếp.
  4. Lấy k khách đầu tiên.
  5. Xóa những khách đã được mời khỏi danh sách chờ.
- Output: `Mời lên máy bay: <mã>, <mã>`.

Các trường hợp bẫy:
- k = 0: Không hợp lệ.
- k lớn hơn số khách chờ: Không hợp lệ.
- Nhập chữ: Không hợp lệ.
- Mời hết khách: Danh sách chờ trở thành danh sách rỗng.

### Chức năng 4: Thoát

- Input: Người dùng chọn 4.
- Output: In số khách còn chờ và kết thúc chương trình.

---

## 2. Luồng chương trình

1. Khởi tạo danh sách bằng `make_passengers()`.
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Nếu chọn 1:
   - Gọi `boarding_order()`.
   - In danh sách đã sắp xếp.
5. Nếu chọn 2:
   - Nhập mã vé, nhóm và ghế.
   - Gọi `check_in()`.
   - Nếu phát sinh lỗi, in thông báo lỗi.
6. Nếu chọn 3:
   - Nhập số khách cần mời.
   - Gọi `board()`.
   - In danh sách mã vé được mời.
7. Nếu chọn 4:
   - In số khách còn chờ.
   - Kết thúc vòng lặp.
8. Nếu lựa chọn không hợp lệ, thông báo và quay lại menu.

---

## 3. Thiết kế khóa so sánh ba tiêu chí

Thứ tự ưu tiên:

| Nhóm | Hạng |
|---|---:|
| Hỗ trợ đặc biệt | 0 |
| SkyBoss | 1 |
| Thường | 2 |

Mỗi hành khách có ba tiêu chí:

- Tiêu chí 1: Hạng nhóm tăng dần.
- Tiêu chí 2: Số hàng ghế giảm dần.
- Tiêu chí 3: Chữ ghế tăng dần.

Khóa so sánh:

`(hạng nhóm, -số hàng ghế, chữ ghế)`

Dấu âm trước số hàng giúp hàng lớn hơn có giá trị khóa nhỏ hơn.

Ví dụ:

- `31A` đứng trước `31F` vì A đứng trước F.
- Hàng 31 đứng trước hàng 12 vì -31 nhỏ hơn -12.
- Hỗ trợ đặc biệt đứng trước SkyBoss và Thường vì hạng nhóm là 0.

---

## 4. Giải thuật Insertion Sort

### Ý tưởng

Insertion Sort chia danh sách thành hai phần:
- Phần bên trái đã được sắp xếp.
- Phần bên phải chưa được sắp xếp.

Mỗi lượt lấy một hành khách ở phần chưa sắp xếp, so sánh khóa với các hành khách bên trái. Những hành khách có khóa lớn hơn được dịch sang phải. Sau đó chèn hành khách đang xét vào vị trí phù hợp.

### Mã giả

```text
Tạo bản sao danh sách hành khách

Với i từ 1 đến độ dài danh sách - 1:
    current = phần tử tại i
    key = khóa của current
    j = i - 1

    Trong khi j >= 0 và khóa phần tử j > key:
        Dịch phần tử j sang vị trí j + 1
        Giảm j đi 1

    Chèn current vào vị trí j + 1

Trả về bản sao đã sắp xếp
```

### Lưu đồ

```text
       Bắt đầu
           |
     Sao chép danh sách
           |
         i = 1
           |
       i < n ?
       /     \
     Sai     Đúng
      |        |
    Kết thúc  Lấy phần tử i
               |
             j = i - 1
               |
        j >= 0 và khóa[j] > khóa hiện tại?
               /       \
             Đúng       Sai
              |          |
       Dịch phần tử       |
       j sang phải        |
              |           |
           j = j - 1      |
              |           |
              +---- quay lại
                          |
                Chèn phần tử tại j + 1
                          |
                       i = i + 1
                          |
                     Quay lại i < n
```

---

## 5. Chạy tay trên 6 hành khách mẫu

Danh sách ban đầu:

| Mã vé | Nhóm | Ghế |
|---|---|---|
| VJ1001 | Thường | 12C |
| VJ1002 | SkyBoss | 2A |
| VJ1003 | Thường | 31F |
| VJ1004 | Hỗ trợ đặc biệt | 18B |
| VJ1005 | Thường | 31A |
| VJ1006 | SkyBoss | 1C |

### Lượt 1: Xét VJ1002

VJ1002 thuộc nhóm SkyBoss, có hạng ưu tiên cao hơn nhóm Thường của VJ1001.

Chèn VJ1002 lên trước VJ1001.

Kết quả:

`VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006`

### Lượt 2: Xét VJ1003

VJ1003 thuộc nhóm Thường, nên đứng sau các khách SkyBoss và trước VJ1001 vì hàng 31 lớn hơn hàng 12.

Kết quả:

`VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006`

### Lượt 3: Xét VJ1004

VJ1004 thuộc nhóm Hỗ trợ đặc biệt nên được đưa lên đầu danh sách.

Kết quả:

`VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006`

### Lượt 4: Xét VJ1005

VJ1005 thuộc nhóm Thường, ghế 31A.

Cùng hàng 31 với VJ1003 nhưng chữ A đứng trước F, nên VJ1005 được đưa lên trước VJ1003.

Kết quả:

`VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006`

### Lượt 5: Xét VJ1006

VJ1006 thuộc nhóm SkyBoss, có hàng ghế 1C.

VJ1002 cũng thuộc SkyBoss nhưng ở hàng 2A. Hàng 2 lớn hơn hàng 1 nên VJ1006 đứng sau VJ1002.

Danh sách không cần dịch chuyển.

### Kết quả cuối cùng

| Thứ tự | Mã vé | Nhóm | Ghế |
|---:|---|---|---|
| 1 | VJ1004 | Hỗ trợ đặc biệt | 18B |
| 2 | VJ1002 | SkyBoss | 2A |
| 3 | VJ1006 | SkyBoss | 1C |
| 4 | VJ1005 | Thường | 31A |
| 5 | VJ1003 | Thường | 31F |
| 6 | VJ1001 | Thường | 12C |

---

## 6. Đánh giá độ phức tạp

Gọi n là số hành khách.

- Trường hợp tốt nhất: O(n), khi danh sách đã đúng thứ tự.
- Trường hợp trung bình: O(n²).
- Trường hợp xấu nhất: O(n²), khi danh sách ngược thứ tự.
- Bộ nhớ phụ: O(n), do tạo bản sao danh sách.

Insertion Sort phù hợp với bài toán vì danh sách khách check-in thường gần như đã được sắp xếp. Thuật toán có thể xử lý hiệu quả khi chỉ có một số ít hành khách mới được thêm vào.
