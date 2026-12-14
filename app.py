PHI_DONG_GOI = 5000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ

def them_vao_gio(ma_mon, so_luong):
    pass

def xem_gio_hang():
    pass

def thanh_toan(tien_khach_dua):
    pass

if __name__ == "__main__":
    print("Đặt món căng tin")

def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False
    for item in mon:
        if item["ma"] == ma_mon:
            so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
            if so_luong_moi > item["con_lai"]:
                return False
            gio_hang[ma_mon] = so_luong_moi
            return True
    return False

if __name__ == "__main__":
    print("=== Test Tính năng 1: Thêm vào giỏ ===")
    print("Thêm 2 Bánh mì (M01):", them_vao_gio("M01", 2))         
    print("Cộng thêm 3 Bánh mì (M01):", them_vao_gio("M01", 3))     
    print("Thêm vượt quá tồn kho (M02 - còn 5):", them_vao_gio("M02", 6))  
    print("Thêm món không tồn tại (M99):", them_vao_gio("M99", 1))  
    print("Giỏ hàng hiện tại:", gio_hang)

def xem_gio_hang():
    if not gio_hang:
        return 0
    tong_tien = 0
    bang_mon = {item["ma"]: item for item in mon}
    for ma_mon, sl in gio_hang.items():
        if ma_mon in bang_mon:
            ten = bang_mon[ma_mon]["ten"]
            thanh_tien = bang_mon[ma_mon]["gia"] * sl
            tong_tien += thanh_tien
            print(f"- {ten}: SL {sl}, Thành tiền {thanh_tien}")
    return tong_tien

def thanh_toan(tien_khach_dua):
    pass


if __name__ == "__main__":
    print("=== Test Tính năng 2: Xem giỏ hàng ===")
    print("Giỏ trống -> Tổng tiền:", xem_gio_hang())  # Mong đợi: 0

    them_vao_gio("M01", 2)  # 2 * 15000 = 30000
    them_vao_gio("M03", 3)  # 3 * 5000 = 15000
    tong = xem_gio_hang()
    print("Tổng tiền các món (chưa gồm phí đóng gói):", tong)

def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1
    tong_tien_mon = 0
    bang_mon = {item["ma"]: item for item in mon}
    for ma_mon, sl in gio_hang.items():
        if ma_mon in bang_mon:
            tong_tien_mon += bang_mon[ma_mon]["gia"] * sl
    tong_phai_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < tong_phai_tra:
        return -1
    for ma_mon, sl in gio_hang.items():
        if ma_mon in bang_mon:
            bang_mon[ma_mon]["con_lai"] -= sl
    gio_hang.clear()
    return tien_khach_dua - tong_phai_tra

if __name__ == "__main__":
    print("=== Test Tính năng 3: Thanh toán ===")
    print("Thanh toán khi giỏ trống:", thanh_toan(100000))  
    them_vao_gio("M01", 2) 
    print("Khách đưa thiếu tiền (20000):", thanh_toan(20000)) 
    print("Giỏ hàng sau khi thiếu tiền:", gio_hang)  

    print("Khách đưa 50000 -> Tiền thừa:", thanh_toan(50000))  
    print("Giỏ hàng sau thanh toán:", gio_hang)  
    print("Số lượng M01 còn lại:", mon[0]["con_lai"])  