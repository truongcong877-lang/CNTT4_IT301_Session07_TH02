# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                | Thông báo trong các bẫy                                           |
| --------- | ------------------- | --------------------------------------- | ----------------------------------------------------------------- |
| 1         | không               | hiển thị sơ đồ và hiện số ghế còn trống | các hàng dùng chung, đặt ghế hàng A không được đổi sang hàng khác |
| 2         | str                 | in thông báo đặt ghê thành công         | lỗi ghế không hợp lệ, ghế ngoài phòng chiếu, ghế đã có người đặt  |
| 3         | str                 | in thông báo huỷ ghế thành công         | lỗi ghế đã có người khác đặt, ghế chưa được đặt                   |
| 4         | int                 | in ra gợi ý đặt từ ghế này đến ghế này  | lỗi số người phải là số nguyên và nằm trong khoảng 1-10           |
| 5         | str                 | thoát chương trình                      | lựa chọn không hợp lệ, phải chọn từ 1-5                           |

## 2. Luồng chương trình

dùng while để chạy menu đến khi thoát
chức năng 1: duyệt toàn bộ danh sách và in ra sơ đồ phòng chiếu
chức năng 2: chọn ghế muốn đặt, kiểm tra xem ghế còn trống, đã có người đặt, ghế hợp lệ không và in ra thông báo
chức năng 3: chọn ghế muốn huỷ, kiểm tra xem ghế có phải mình đã đặt không, ghế chưa được đặt, ghế hợp lệ không và in ra thông báo
chức năng 4: nhập số ghế ngồi cạnh nhau từ 1 đến 10, hệ thống duyệt và tìm các ghế gần nhau đủ điều kiện với số ghế nhập vào và in gợi ý
chức năng 5: thoát chương trình

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

sơ đồ tham chiếu của [["."] _ 3] _ 2: cùng trỏ đến 1 địa chỉ
sơ đồ tham chiếu của [["."] _ for_in range(cols)] _ for_in range (rows): tạo mỗi phần tử 1 địa chỉ riêng

kiểm chứng bằng is:
[["."] _ 3] _ 2: true
[["."] _ for_in range(cols)] _ for_in range (rows): false

## 4. Công thức chỉ số và Big-O

| Thao tác               | Big-O theo R, C | Lý do                                                                                                                     |
| ---------------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------- |
| đặt/huỷ ghế            | O(1)            | đổi tên ghế sang chỉ số và truy cập trực tiếp đến hall[r][c]                                                              |
| đếm ghế trống          | O(n)            | phải duyệt qua toàn bộ hàng và ghế trên mỗi hàng để đến ô "."                                                             |
| tìm khối ghế cạnh nhau | O(n)            | duyệt qua từng hàng tối đa 1 lần từ phải sang trái, trường hợp xấu nhất là quết hết qua r\*c mà không đủ số ghế liền nhau |
