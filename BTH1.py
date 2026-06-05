cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("======SHOPEE CART MANAGEMENT SYSTEM========")
    print("1. Xem chi tiết giỏ hàng và tính tổng tiền\n" +
          "2. Thêm sản phẩm mới / Cộng dồn số lượng\n" +
          "3. Cập nhật số lượng của một sản phẩm\n" +
          "4. Xóa sản phẩm khỏi giỏi hàng\n" +
          "5. Thoát chương trình!")
    
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            print("-Chi tiết giỏi hàng-")
            print(f"{'STT':<3} | {'Mã SP':<5} | {'Tên sản phẩm':<20} | {'SL':<3} | {'Đơn giá':<10} | {'Thành tiền':<15}" )
            total_product = 0; total_money = 0; 
            for index, value in enumerate(cart_items, start=1):
                money_product = value.get('number')*value.get('price')
                print(f"{index:<3} | {value.get('id'):<5} | {value.get('name'):<20} | {value.get('number'):<3} | {value.get('price'):<10} | {money_product:<15}" )
                total_product += value.get('number')
                total_money += money_product
            print("Tổng số lượng sản phẩm trong giỏ:",total_product)
            print("TỔNG TIỀN THANH TOÁN:",total_money)
        case "2":
            pro_id = input("Nhập mã sản phẩm: ")
            pro_name = input("Nhập vào tên sản phẩm: ")
            while True:
                pro_number = input("Nhập vào số lượng: ")
                if (pro_number.isdigit()):
                    pro_number = int(pro_number)
                    break
                else:
                    print("Bạn nhập không hợp lệ!")
            while True:
                pro_price = input("Nhập vào đơn giá: ")
                if (pro_price.isdigit()):
                    pro_price = int(pro_price)
                    break
                else:
                    print("Bạn nhập không phải số!")   
            #  Kiểm tra tồn tại hay không = > Dùng forr để tìm kiếm
            found = False; 
            for index, value in enumerate(cart_items):
                if (pro_id == value.get("id")):
                    print("Có tồn tại, tiến hành cập nhật!")
                    cart_items[index]["number"] += pro_number; 
                    found = True
                    break   
            if (not found):        
                print("Không có tồn tại, tiến thành thêm mới!")
                new_product = {
                    "id": pro_id, 
                    "name": pro_name, 
                    "number": pro_number, 
                    "price": pro_price
                }
                cart_items.append(new_product)
        case "3":
            update_pro_id = input("Nhập vào id cần cập nhật: ") 
            while True:
                update_pro_number = input("Nhập vào số lượng cần cập nhật: ")
                if (update_pro_number.isdigit()):
                    update_pro_number = int(update_pro_number)
                    break
                else:
                    print("Bạn nhập không hợp lệ!")
            found = False; 
            for index, value in enumerate(cart_items):
                if (update_pro_id == value.get("id")):
                    print("Có tồn tại, tiến hành cập nhật!")
                    cart_items[index]["number"] = update_pro_number; 
                    found = True
                    break  
            if (not found):        
                print("Không có tồn tại")
        case "4":
            del_pro_id = input("Nhập vào id cần xóa: ") 
            found = False; 
            for index, value in enumerate(cart_items):
                if (del_pro_id == value.get("id")):
                    print("Có tồn tại, tiến hành xóa!")
                    del cart_items[index]
                    found = True
                    break  
            if (not found):        
                print("Không có tồn tại")
            print()
        case "5":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")