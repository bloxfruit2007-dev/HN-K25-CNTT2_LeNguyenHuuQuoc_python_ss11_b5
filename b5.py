# Khởi tạo ban đầu
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

# vòng lặp tạo menu
while True:
    print("HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input('Nhập lựa chọn của bạn: ').strip()

    # sd match cases
    match choice:
        # hiển thị danh sách sản phẩm
        case '1':
            print('Danh sách sản phẩm hiện tại')
            if len(product_list) == 0:
                print('Danh sách hiện tại đang rỗmg!')
                continue

            # duyệt danh sách và phân loại tồn kho
            for index, item in enumerate(product_list, start=1):
                qty = item['quantity']        

                # phân lạoi trạng thái rồn kho 
                if qty == 0:
                    status = 'Hết hàng'
                elif qty <= 5:
                    status = 'Sắp hết hàng'
                else:
                    status ='Còn hàng'

                #in thông tin sản phẩm
                print(f'{index}. MÃ SP: {item['product_id']} | Tên: {item['product_name']} | Giá: {item['price']} | Tồn kho: {qty} | Đã bán: {item['sold']} | Đổi trả: {item['returned']} | Giảm giá: {item['discount']}% | Trạng thái: {status}')

        # cn2 bán sản phẩm cho khách
        case '2':
            print('Bán sản phẩm cho khách hàng')
            raw_id = input('Nhập mã sản phẩm muốn mua: ').strip().upper()
            raw_qty = input('Nhập số lượng khách mua: ').strip()

            # tìm kiếm sản phẩm có tôn tịa kô
            target_prd = None
            for item in product_list:
                if item['product_id'] == raw_id:
                    target_prd = item
                    break

            # bẫy 2 sp k tôn tại
            if target_prd is None:
                print('Sản phẩm không tồn tại')
                continue

            # kiểm tra định dạng có sl mua không hợp lệ
            if not raw_qty.isdigit():
                print('Số lượng mua phải nguyên dương hợp lệ')
                continue

            int_qty = int(raw_qty)
            if int_qty <= 0:
                print('Số lượng khách mua phải > 0')
                continue

            # bẫy 3 vượt quá tồn kho
            if int_qty > target_prd['quantity']:
                print("Số lượng trong kho không đủ để bán")
                continue

            price_after = target_prd["price"] * (100 - target_prd["discount"]) / 100
            total = price_after * int_qty
            
            # trừ kho và tăng biến đếm
            target_prd["quantity"] -= int_qty
            target_prd["sold"] += int_qty
            
            print(f"Giao dịch thành công!")
            print(f"Tổng tiền khách cần thanh toán: {total:,}")

        #cn3 xử lí sản phẩm đổi trả
        case '3':
            raw_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper() 
            raw_qty = input("Nhập số lượng đổi/trả: ").strip()
            
            # tìm sản phẩm trong danh sách
            target_prod = None
            for item in product_list:
                if item["product_id"] == raw_id:
                    target_prod = item
                    break
                    
            # bẫy 4 sp đổi trả k tồn tại
            if target_prod is None:
                print("Không tìm thấy sản phẩm cần đổi trả")
                continue
                
            # Ktra định dạng sl đổi trả
            if not raw_qty.isdigit():
                print("Số lượng đổi trả phải là số nguyên dương")
                continue
                
            int_qty = int(raw_qty)
            if int_qty <= 0:
                print("Số lượng đổi trả phải lớn hơn 0")
                continue
                
            # bẫy 5 sl đổi trả vượt quá sl đã bán
            if int_qty > target_prod["sold"]:
                print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                continue
                
            # hoàn kho cập nhật sl đổi trả 
            target_prod["sold"] -= int_qty
            target_prod["quantity"] += int_qty
            target_prod["returned"] += int_qty
            
            # tiền hoàn lại dựa trên giá sau giảm hiện tại
            price_after_discount = target_prod["price"] * (100 - target_prod["discount"]) / 100
            refund_amount = price_after_discount * int_qty
            
            print(f"Số tiền cần hoàn lại cho khách: {refund_amount:,}")

        # cn4 áp dugnj giảm giá
        case '4':
            raw_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()  # bẫy 1 chuẩn hoá mã sp
            raw_discount = input("Nhập phần trăm giảm giá (0 - 70): ").strip()
            
            # Tìm sản phẩm trong danh sách
            target_prod = None
            for item in product_list:
                if item["product_id"] == raw_id:
                    target_prod = item
                    break
                    
            if target_prod is None:
                print("Không tìm thấy sản phẩm trên hệ thống!")
                continue
                
            # bẫy 6 phần trăm giảm giá không hợp lệ kiểm tra chữ số âm hoặc vượt quá 70
            if not raw_discount.isdigit():
                print("Phần trăm giảm giá không hợp lệ")
                continue
                
            int_discount = int(raw_discount)
            if not (0 <= int_discount <= 70):
                print("Phần trăm giảm giá không hợp lệ")
                continue
                
            #cập nhật giảm giá
            target_prod["discount"] = int_discount
            print(f"Đã áp dụng mức giảm giá {int_discount}%")
        
        # cn5 thêm sp vào kho
        case "5":
            raw_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()  # bẫy 1 chuẩn hoá mã sp
            raw_qty = input("Nhập số lượng nhập thêm: ").strip()
            
            # Tìm sản phẩm trong danh sách
            target_prod = None
            for item in product_list:
                if item["product_id"] == raw_id:
                    target_prod = item
                    break
                    
            if target_prod is None:
                print("Không tìm thấy sản phẩm trên hệ thống")
                continue
                
            # Ktra số lượng nhập thêm hợp lệ
            if not raw_qty.isdigit():
                print("[Số lượng nhập thêm phải là số nguyên dương hợp lệ")
                continue
                
            int_qty = int(raw_qty)
            if int_qty <= 0:
                print("Số lượng nhập thêm phải lớn hơn 0")
                continue
                
            # dồn sl
            target_prod["quantity"] += int_qty
            print(f"Thành công")

        case "6":
            print("Thoát chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")