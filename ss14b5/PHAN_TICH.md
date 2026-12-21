# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Kiểm tra giao dịch | Tài khoản và số tiền dạng chuỗi | Cho phép hoặc chặn giao dịch | Lỗi số tài khoản hoặc số tiền |
| Thêm tài khoản | Tài khoản dạng chuỗi | Thêm vào danh sách cảnh báo | Tài khoản đã tồn tại |
| Kiểm tra một lô | Chuỗi tài khoản cách nhau bằng dấu phẩy | Số tài khoản bị chặn | Lỗi số tài khoản |
| Đo tra cứu | Các kích thước dạng số | Thời gian tra cứu list và set | Không có |

## 2. Luồng chương trình

Tạo set từ danh sách cảnh báo rồi chạy menu. Chuẩn hóa dữ liệu trước khi tra cứu và báo lỗi khi dữ liệu không hợp lệ.

## 3. Số đo trên máy của bạn

| n | list (ms) | set (ms) | Tỉ lệ khi n gấp đôi |
|---|---|---|---|
| | | | |

## 4. Big-O của in trên list và set

List là O n. Set trung bình là O 1.

## 5. Kết luận gửi ban quản lý

Nên dùng set để tra cứu nhanh khi danh sách tài khoản lớn.
