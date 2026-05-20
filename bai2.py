print(" --- HỆ THỐNG GỪI EMAIL THƯỜNG TẾT --- ")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân viên số", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ Liệu
    working_days = int(input ("Nhập số ngày công trong tháng: "))

# Kiểm tra diều kiện
    if working_days == 0:
        print ("CẢNH BAO: Nhân viên nghi ca thang. Khong xet duyet thưong.")
    else:
        bonus_amount = working_days * 200000
        print("> Đã gui Email: Chúc mung nhận dược", bonus_amount, "VNĐ tien thưởng!")

print ("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

'''
    de if working_days == 0 thi chuong trinh van chay tiep va tinh tien luong thuong
    ta nen them else de sua loi chuong trinh
'''
