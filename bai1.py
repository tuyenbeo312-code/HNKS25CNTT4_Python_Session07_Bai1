student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "
# dùng strip để xóa khoảng trắng hai đầu chuỗi vaf title để viết hoa chữ cái đầu mỗi từ
student_name = student_name.strip().title()
# tiếp tục strip để xóa khoảng trắng hai đầu và upper để chuyển toàn bộ sang chữ hoa
student_code = student_code.strip().upper()
# dùng strip để xóa khoảng trắng hai đầu và lower để chuyển email sang chữ thường
email = email.strip().lower()
print(f"họ tên: {student_name}")
print(f"mã học viên: {student_code}")
print(f"email: {email}")
# giải thích 
# strip không sửa trực tiếp chuỗi gốc mà nó chỉ tạo ra chuỗi mới đã xử lý
# title cũng trả về chuỗi mới nhưng code cũ không lưu lại kết quả
# upper không thay đổi biến student_code vì chuỗi python có tính bất biến không thể thay đổi thêm sửa xoá sau khi đã khởi tạo
# lower chỉ tạo chuỗi mới viết thường nếu không gán lại thì email cũ vẫn giữ nguyên
# muốn phương thức xử lý chuỗi có hiệu lực phải gán lại kết quả cho biến ban đầu hoặc biến mới