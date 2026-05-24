order_list = ["GE001", "GE002", "GE003"]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")

                for index in range(len(order_list)):
                    print(f"{index + 1}. {order_list[index]}")

        case 2:
            order_code = input(
                "Nhập mã đơn hàng mới: "
            ).strip().upper()

            order_list.append(order_code)

            print("Thêm đơn hàng thành công!")

        case 3:
            order_code = input(
                "Nhập mã đơn hàng cần xóa: "
            ).strip().upper()

            if order_code in order_list:

                order_list.remove(order_code)

                print("Xóa đơn hàng thành công!")

            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case 4:
            print("Thoát chương trình.")
            break

        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")