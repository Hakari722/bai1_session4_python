print("HỆ THỐNG TÍNH GIẢM GIÁ RIKKEI STORE")
total_money = int(input("Nhập tổng số tiền hóa đơn: "))
if total_money >= 500000:
    discount = total_money * 0.1
else:
    discount = 0
final_money = total_money - discount
print("Số tiền giảm giá:", discount, "VND")
print("Số tiền khách phải trả:", final_money, "VND")