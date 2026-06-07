players = [
    {
        "ma_ct": "CR7",
        "ten_ct": "Ronaldo",
        "so_tran": 20,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 35,
        "danh_hieu": "Bạc"
    },
    {
        "ma_ct": "LM10",
        "ten_ct": "Messi",
        "so_tran": 25,
        "ban_thang": 18,
        "kien_tao": 10,
        "diem_thanh_tich": 46,
        "danh_hieu": "Vàng"
    },
    {
        "ma_ct": "MB7",
        "ten_ct": "Mbappe",
        "so_tran": 22,
        "ban_thang": 8,
        "kien_tao": 3,
        "diem_thanh_tich": 19,
        "danh_hieu": "Đồng"
    }
]


def tinh_diem_danh_hieu(ban_thang, kien_tao):
    diem = ban_thang * 2 + kien_tao

    if diem > 40:
        danh_hieu = "Vàng"
    elif diem > 20:
        danh_hieu = "Bạc"
    else:
        danh_hieu = "Đồng"

    return diem, danh_hieu


def hien_thi_ds():
    if len(players) == 0:
        print("Danh sách rỗng!")
        return

    print("\nDANH SÁCH CẦU THỦ")
    print("-" * 100)
    print(f"{'Mã':<10}{'Tên':<20}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm':<10}{'Danh hiệu'}")
    print("-" * 100)

    for p in players:
        print(
            f"{p['ma_ct']:<10}"
            f"{p['ten_ct']:<20}"
            f"{p['so_tran']:<10}"
            f"{p['ban_thang']:<12}"
            f"{p['kien_tao']:<10}"
            f"{p['diem_thanh_tich']:<10}"
            f"{p['danh_hieu']}"
        )


def them_cau_thu():
    ma_ct = input("Nhập mã cầu thủ: ").upper()

    for p in players:
        if p["ma_ct"] == ma_ct:
            print("Mã cầu thủ đã tồn tại!")
            return

    ten_ct = input("Nhập tên cầu thủ: ")

    so_tran = int(input("Nhập số trận: "))
    ban_thang = int(input("Nhập số bàn thắng: "))
    kien_tao = int(input("Nhập số kiến tạo: "))

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Dữ liệu phải >= 0")
        return

    diem, danh_hieu = tinh_diem_danh_hieu(ban_thang, kien_tao)

    players.append({
        "ma_ct": ma_ct,
        "ten_ct": ten_ct,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": danh_hieu
    })

    print("Thêm thành công!")


def cap_nhat():
    ma_ct = input("Nhập mã cầu thủ cần cập nhật: ").upper()

    for p in players:
        if p["ma_ct"] == ma_ct:
            p["ban_thang"] = int(input("Nhập bàn thắng mới: "))
            p["kien_tao"] = int(input("Nhập kiến tạo mới: "))

            diem, danh_hieu = tinh_diem_danh_hieu(
                p["ban_thang"],
                p["kien_tao"]
            )

            p["diem_thanh_tich"] = diem
            p["danh_hieu"] = danh_hieu

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy cầu thủ!")


def xoa_cau_thu():
    ma_ct = input("Nhập mã cầu thủ cần xóa: ").upper()

    for p in players:
        if p["ma_ct"] == ma_ct:
            confirm = input("Bạn có chắc muốn xóa? (Y/N): ").upper()

            if confirm == "Y":
                players.remove(p)
                print("Xóa thành công!")
            else:
                print("Đã hủy xóa.")
            return

    print("Không tìm thấy cầu thủ!")


def tim_kiem():
    keyword = input("Nhập mã hoặc tên cầu thủ: ").lower()

    found = False

    for p in players:
        if keyword in p["ma_ct"].lower() or keyword in p["ten_ct"].lower():
            print(p)
            found = True

    if not found:
        print("Không tìm thấy cầu thủ!")


def sap_xep():
    print("1. Theo điểm thành tích giảm dần")
    print("2. Theo bàn thắng giảm dần")

    choice = input("Chọn: ")

    if choice == "1":
        players.sort(
            key=lambda x: x["diem_thanh_tich"],
            reverse=True
        )
    elif choice == "2":
        players.sort(
            key=lambda x: x["ban_thang"],
            reverse=True
        )

    print("Đã sắp xếp!")
    hien_thi_ds()


def thong_ke_danh_hieu():
    vang = 0
    bac = 0
    dong = 0

    for p in players:
        if p["danh_hieu"] == "Vàng":
            vang += 1
        elif p["danh_hieu"] == "Bạc":
            bac += 1
        else:
            dong += 1

    print(f"Vàng: {vang}")
    print(f"Bạc: {bac}")
    print(f"Đồng: {dong}")


def thong_ke_so_luong():
    ket_qua = {}

    for p in players:
        danh_hieu = p["danh_hieu"]

        if danh_hieu not in ket_qua:
            ket_qua[danh_hieu] = 1
        else:
            ket_qua[danh_hieu] += 1

    for key, value in ket_qua.items():
        print(f"{key}: {value}")


def nhieu_it_nhat():
    if len(players) == 0:
        print("Danh sách rỗng!")
        return

    max_diem = max(players, key=lambda x: x["diem_thanh_tich"])
    min_diem = min(players, key=lambda x: x["diem_thanh_tich"])

    print("\nCẦU THỦ NHIỀU THÀNH TÍCH NHẤT")
    print(max_diem)

    print("\nCẦU THỦ ÍT THÀNH TÍCH NHẤT")
    print(min_diem)


while True:
    print("\n========== QUẢN LÝ CẦU THỦ ==========")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Cầu thủ nhiều và ít thành tích nhất")
    print("10. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        hien_thi_ds()

    elif choice == "2":
        them_cau_thu()

    elif choice == "3":
        cap_nhat()

    elif choice == "4":
        xoa_cau_thu()

    elif choice == "5":
        tim_kiem()

    elif choice == "6":
        sap_xep()

    elif choice == "7":
        thong_ke_danh_hieu()

    elif choice == "8":
        thong_ke_so_luong()

    elif choice == "9":
        nhieu_it_nhat()

    elif choice == "10":
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")
