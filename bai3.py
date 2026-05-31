product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                p = product_list[i]
                print(f"{i+1}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        exists = False
        for p in product_list:
            if p["product_id"] == product_id:
                exists = True
                break
        if exists:
            print("Mã sản phẩm bị trùng")
        else:
            product_name = input("Nhập tên sản phẩm: ")
            price_input = input("Nhập giá sản phẩm: ")
            quantity_input = input("Nhập số lượng sản phẩm: ")
            if price_input.isdigit() and quantity_input.isdigit():
                price = int(price_input)
                quantity = int(quantity_input)
                if price > 0 and quantity > 0:
                    product_list.append({"product_id": product_id, "product_name": product_name, "price": price, "quantity": quantity})
                    print("Thêm sản phẩm thành công")
                else:
                    print("Giá/Số lượng không hợp lệ")
            else:
                print("Giá/Số lượng không hợp lệ")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        found = False
        for p in product_list:
            if p["product_id"] == product_id:
                found = True
                p["product_name"] = input("Nhập tên sản phẩm mới: ")
                price_input = input("Nhập giá sản phẩm mới: ")
                quantity_input = input("Nhập số lượng tồn kho mới: ")
                if price_input.isdigit() and quantity_input.isdigit():
                    price = int(price_input)
                    quantity = int(quantity_input)
                    if price > 0 and quantity > 0:
                        p["price"] = price
                        p["quantity"] = quantity
                        print("Cập nhật sản phẩm thành công")
                    else:
                        print("Giá/Số lượng không hợp lệ")
                else:
                    print("Giá/Số lượng không hợp lệ")
                break
        if not found:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        found = False
        for p in product_list:
            if p["product_id"] == product_id:
                product_list.remove(p)
                found = True
                print("Xóa sản phẩm thành công")
                break
        if not found:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
