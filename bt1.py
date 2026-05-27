art_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True :
    print("===================================")
    print("        shoppe cart maneger        ")
    print("===================================")
    print("1.xem chi tiết đơn hàng và tính tiền")
    print("2.thêm sản phẩm mới và cộng dồn só lượng")
    print("3.cập nhật số lượng của mỗi sản phẩm")
    print("4.xoá sản phẩm khỏi giỏ hàng")
    print("5.thoát chương trình")
    print("====================================")
    choice = input("mời bạn chọn chức năng (1-5)")

    match choice :
        case "1" :
            print("---- chi tiết giỏ hàng -------")
            print(f"{"STT" :<6} | {"MASP" :<8} | {"Tên sản phẩm" :<25} | {"SL" :<4} | {"đơn giá" :<15} | {"thành tiền" :<15}")
            print("-" * 100)
            tong_so_luong = 0 
            tong_tien = 0 
            for index, i in enumerate(art_items , start=1) :
                msp = i[0]
                name = i[1]
                sl = i[2]
                price = i[3]
                tong_so_luong += sl 
                tong_tien = sl * price
                print(f"{index :<6} | {msp :<8} | {name :<25} |{sl :<4} | {price :<15} | {tong_tien :<15}")
            print("-"*100)
            print("==> tổng số lượng sản phẩm trong giỏ " , tong_so_luong)
            print("==> tổng tiền thành toán ", tong_tien)

        case "2" :
            ma_san_pham = input("nhập mã sản phẩm")
            ten_san_pham = input("nhập tên sản phẩm")
            so_luong = int(input("nhập vào số lượng"))
            don_gia = float(input("nhập vào đơn giá"))
            if so_luong <= 0 or don_gia < 0 :
                print("lỗi không thực hiện được thao tác")
                continue
            tim_thay = False 
            for i in art_items :
                if i[0] == ma_san_pham :
                    i[2] += so_luong 
                    tim_thay = True
                    print("đã cập nhật lại số lượng trong giỏ hàng")
                    break
            if tim_thay == False :
                art_items.append([ma_san_pham,ten_san_pham,so_luong,don_gia])
                print("đã thêm sản phẩm vào danh sách")
        case "3" :
            ma_sp = input("nhập vào mã sản phẩm cần thay đổi")
            qutity = int(input("nhập vào số lương mới cần thay đổi"))
            if qutity < 0 : 
                print("lỗi không thực hiện được")
                continue
            tim_thay = False 
            for i in art_items :
                if i[0] == ma_sp :
                    i[2] = qutity
                    tim_thay = True 
                    print("đã cập nhật số lượng sản phẩm thành công ")
                    break 
            if tim_thay ==False :
                print("không tim thấy mã sản phẩm")
        case "4" :
            tim_thay = False
            ma_sp_xoa = input("nhập vào mã sản phẩm cần xoá")
            for i in art_items:
                if i[0] == ma_sp_xoa:
                    art_items.remove(i)
                    tim_thay = True
                    print("đã xoá sản phẩm")
                    break
            if tim_thay == False :
                print("không tim thấy mã sản phẩm cần xoá")
        case "5" :
            print("thoát chương trình !!!!!!!!!!!!!!!!!!!!!!!!")
            break 
        case "_" :
            print("chỉ chọn từ 1 - 5") 
            continue
