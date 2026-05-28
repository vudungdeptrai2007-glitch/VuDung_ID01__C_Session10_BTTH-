cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("""========== SHOPEE CART MANAGEMENT SYSTEM ==========

[1] Xem chi tiết giỏ hàng & Tính tổng tiền
[2] Thêm sản phẩm mới / Cộng dồn số lượng
[3] Cập nhật số lượng sản phẩm
[4] Xóa sản phẩm khỏi giỏ hàng
[5] Thoát chương trình""")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if choice == "1":
        print("\n===== CHI TIẾT GIỎ HÀNG =====")

        total_quantity = 0
        total_money = 0

        print("STT | Mã SP | Tên Sản Phẩm | SL | Đơn Giá | Thành Tiền")

        for index, item in enumerate(cart_items, start=1):
            product_code = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]

            subtotal = quantity * price

            total_quantity += quantity
            total_money += subtotal

            print(
                index,
                "|",
                product_code,
                "|",
                product_name,
                "|",
                quantity,
                "|",
                f"{price:,}đ",
                "|",
                f"{subtotal:,}đ"
            )

        print("\nTổng số lượng sản phẩm:", total_quantity)
        print("Tổng tiền thanh toán:", f"{total_money:,}đ")

    elif choice == "2":
        product_code = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")

        quantity = int(input("Nhập số lượng: "))
        price = int(input("Nhập đơn giá: "))

        if quantity <= 0 or price < 0:
            print("Dữ liệu không hợp lệ!")
            continue

        found = False

        for item in cart_items:
            if item[0] == product_code:
                item[2] += quantity
                found = True
                print("Đã cộng dồn số lượng sản phẩm.")
                break

        if found == False:
            cart_items.append([
                product_code,
                product_name,
                quantity,
                price
            ])

            print("Đã thêm sản phẩm mới.")

    elif choice == "3":
        product_code = input("Nhập mã sản phẩm cần cập nhật: ")
        new_quantity = int(input("Nhập số lượng mới: "))

        if new_quantity <= 0:
            print("Số lượng không hợp lệ!")
            continue

        found = False

        for item in cart_items:
            if item[0] == product_code:
                item[2] = new_quantity
                found = True
                print("Cập nhật số lượng thành công.")
                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "4":
        product_code = input("Nhập mã sản phẩm cần xóa: ")

        found = False

        for item in cart_items:
            if item[0] == product_code:
                cart_items.remove(item)
                found = True
                print("Xóa sản phẩm thành công.")
                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")