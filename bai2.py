# PHÂN TÍCH LỖI:
# Hàm input() trong Python luôn trả về dữ liệu kiểu chuỗi (str)
# Vì vậy dù nhập 65.5 thì dữ liệu vẫn được lưu là "65.5"

# code sửa

can_nang = float(input("Nhập cân nặng bệnh nhân: "))

print("Cân nặng bệnh nhân:", can_nang)
print(type(can_nang))