# # code mẫu
# student_name = "  nguYEn vAn a  "
# student_code = "  rk-001-python  "
# email = "  Student01@GMAIL.COM  "

# student_name.strip()
# student_name.title()

# student_code.strip()
# student_code.upper()

# email.strip()
# email.lower()

# print("Họ tên:", student_name)
# print("Mã học viên:", student_code)
# print("Email:", email)

# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# Vì sao email.lower() không làm email chuyển thành chữ thường?

# phân tích code không chạy được là do lúc thay đổi định dạng xong lại không gọi lại .
# mà python thì sẽ không thay đổi mảng gốc đã định sẵn nên cần được gọi lại để đúng định dạng mới đã thay đổi

# sửa lỗi code
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()

student_code = student_code.strip().upper()

email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)
