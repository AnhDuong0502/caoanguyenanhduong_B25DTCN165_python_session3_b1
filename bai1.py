print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# Vòng Lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):

# Khởi tạo chiếc hộp dựng tổng tiền
    total_budget = 0

    print ("Đang xử lý nhân viên số", employee_number)
# Nhập mức Lương
    salary = int(input (" Nhập mức Lương (VNĐ): "))

# Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print (" KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUAN BỊ LÀ:", total_budget, "VNĐ")
# lỗi ở đây là do để biến total_budget ở trong vòng lặp nên mỗi lần lặp nó sẽ reset về 0
total_budget = 0
print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")
   
for employee_number in range(1, 4):


    print ("Đang xử lý nhân viên số", employee_number)

    salary = int(input (" Nhập mức Lương (VNĐ): "))

    total_budget = total_budget + salary

print (" KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUAN BỊ LÀ:", total_budget, "VNĐ")