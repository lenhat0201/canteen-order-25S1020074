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