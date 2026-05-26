ghi_chu = ""

while True:
    print("\n=+= HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =+=\n")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")
    
    chon = input("Mời bạn chọn chức năng (1-5): ")
    
    if not chon.isdigit():
        print("\n[LỖI] Lựa chọn không hợp lệ\n")
        continue
    
    chon = int(chon)
    
    if chon == 1:
        ten_gui = input("Nhập tên người gửi: ")
        sdt_gui = input("Nhập số điện thoại người gửi: ")
        dia_chi_lay = input("Nhập địa chỉ lấy hàng: ")
        ten_nhan = input("Nhập tên người nhận: ")
        sdt_nhan = input("Nhập số điện thoại người nhận: ")
        dia_chi_giao = input("Nhập địa chỉ giao hàng: ")
        ghichu_nhap = input("Nhập ghi chú giao hàng: ")
        
        if ten_gui.strip() == "":
            print("\nTên người gửi không được bỏ trống\n")
            continue
        if sdt_gui.strip() == "":
            print("\nSố điện thoại người gửi không được bỏ trống\n")
            continue
        if dia_chi_lay.strip() == "":
            print("\nĐịa chỉ lấy hàng không được bỏ trống\n")
            continue
        if ten_nhan.strip() == "":
            print("\nTên người nhận không được bỏ trống\n")
            continue
        if sdt_nhan.strip() == "":
            print("\nSố điện thoại người nhận không được bỏ trống\n")
            continue
        if dia_chi_giao.strip() == "":
            print("\nĐịa chỉ giao hàng không được bỏ trống\n")
            continue
        if ghichu_nhap.strip() == "":
            print("\nGhi chú giao hàng không được bỏ trống\n")
            continue
        
        ten_gui_chuan = ten_gui.strip().title()
        ten_nhan_chuan = ten_nhan.strip().title()
        dia_chi_lay_chuan = dia_chi_lay.strip()
        dia_chi_giao_chuan = dia_chi_giao.strip()
        ghichu_chuan = ghichu_nhap.strip()
        
        ghi_chu = ghichu_chuan
        
        do_dai = len(ghichu_chuan)
        so_tu = len(ghichu_chuan.split())
        ghichu_thuong = ghichu_chuan.lower()
        ghichu_hoa = ghichu_chuan.upper()

        print("\n===== BÁO CÁO THỐNG KÊ =====\n")
        print("Tên người gửi:", ten_gui_chuan)
        print("Tên người nhận:", ten_nhan_chuan)
        print("Địa chỉ lấy hàng:", dia_chi_lay_chuan)
        print("Địa chỉ giao hàng:", dia_chi_giao_chuan)
        print("Ghi chú giao hàng:", ghichu_chuan)
        print("Độ dài ghi chú:", do_dai)
        print("Số lượng từ:", so_tu)
        print("Ghi chú chữ thường:", ghichu_thuong)
        print("Ghi chú chữ hoa:", ghichu_hoa)

    elif chon == 2:
        ma_nhap = input("Nhập mã đơn hàng: ")
        if ma_nhap.strip() == "":
            print("\nMã đơn hàng không được bỏ trống\n")
            continue
        
        ma_chuan = ma_nhap.strip().upper().replace(" ", "-")
        if not ma_chuan.startswith("GRAB-"):
            ma_chuan = "GRAB-" + ma_chuan
        
        print("Mã đơn hàng ban đầu:", ma_nhap)
        print("Mã đơn hàng chuẩn hóa:", ma_chuan)

    elif chon == 3:
        sdt_gui = input("Nhập số điện thoại người gửi: ")
        sdt_nhan = input("Nhập số điện thoại người nhận: ")
        
        if not (sdt_gui.isdigit() and sdt_nhan.isdigit()):
            print("\nSố điện thoại không hợp lệ\n")
        elif len(sdt_gui) != 10 or len(sdt_nhan) != 10:
            print("\nSố điện thoại không hợp lệ:\nSố điện thoại phải có đúng 10 ký tự\n")
        else:
            sdt_gui_an = sdt_gui[:3] + "*****" + sdt_gui[-2:]
            sdt_nhan_an = sdt_nhan[:3] + "*****" + sdt_nhan[-2:]
            print("SĐT người gửi:", sdt_gui_an)
            print("SĐT người nhận:", sdt_nhan_an)

    elif chon == 4:
        if ghi_chu == "":
            print("\nChưa có ghi chú giao hàng để tìm kiếm\n")
            continue
        
        tu_cu = input("Nhập từ khóa cần tìm: ")
        tu_moi = input("Nhập từ khóa thay thế: ")
        
        if tu_cu in ghi_chu:
            so_lan = ghi_chu.count(tu_cu)
            ghi_chu_moi = ghi_chu.replace(tu_cu, tu_moi)
            print("Số lần xuất hiện:", so_lan)
            print("\nGhi chú sau khi thay thế:\n")
            print(ghi_chu_moi)
            ghi_chu = ghi_chu_moi
        else:
            print("\nKhông tìm thấy từ khóa\n")

    elif chon == 5:
        print("\nThoát chương trình\n")
        break

    else:
        print("\n[LỖI] Vui lòng chọn từ 1 đến 5\n")