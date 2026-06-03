# Danh sach don hang ban dau
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HE THONG QUAN LY DON HANG GRAB EXPRESS =====")
    print("1. Hien thi danh sach don hang")
    print("2. Cap nhat danh sach don hang")
    print("3. Thong ke don hang theo trang thai")
    print("4. Thoat chuong trinh")

    choice = input("Nhap lua chon: ")

    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap lai!")
        continue

    choice = int(choice)

    if choice == 1:
        if len(order_list) == 0:
            print("Danh sach don hang hien dang trong.")
        else:
            print("Danh sach don hang hien tai:")
            for i in range(len(order_list)):
                print(f"{i + 1}. {order_list[i]}")

    elif choice == 2:
        while True:
            print("\n----- CAP NHAT DANH SACH DON HANG -----")
            print("1. Them don hang moi")
            print("2. Sua don hang theo vi tri")
            print("3. Xoa don hang theo vi tri")
            print("4. Quay lai menu chinh")

            sub_choice = input("Nhap lua chon: ")

            if not sub_choice.isdigit():
                print("Lua chon khong hop le, vui long nhap lai!")
                continue

            sub_choice = int(sub_choice)

            if sub_choice == 1:
                order_code = input("Nhap ma don hang: ")
                status = input("Nhap trang thai: ")

                order_code = order_code.strip().upper()
                status = status.strip().upper()

                order = order_code + " - " + status

                order_list.append(order)

                print("Them don hang thanh cong!")

            elif sub_choice == 2:
                position = input("Nhap vi tri can sua: ")

                if not position.isdigit():
                    print("Vi tri khong hop le!")
                    continue

                position = int(position)

                if position < 1 or position > len(order_list):
                    print("Khong ton tai don hang o vi tri nay!")
                    continue

                order_code = input("Nhap ma don hang moi: ")
                status = input("Nhap trang thai moi: ")

                order_code = order_code.strip().upper()
                status = status.strip().upper()

                order_list[position - 1] = (
                    order_code + " - " + status
                )

                print("Cap nhat thanh cong!")

            elif sub_choice == 3:
                position = input("Nhap vi tri can xoa: ")

                if not position.isdigit():
                    print("Vi tri khong hop le!")
                    continue

                position = int(position)

                if position < 1 or position > len(order_list):
                    print("Khong ton tai don hang o vi tri nay!")
                    continue

                deleted_order = order_list.pop(position - 1)

                print("Da xoa don hang:")
                print(deleted_order)

            elif sub_choice == 4:
                break

            else:
                print("Lua chon khong hop le, vui long nhap lai!")

    elif choice == 3:
        pending = 0
        delivering = 0
        completed = 0
        cancelled = 0

        for order in order_list:
            parts = order.split(" - ")

            if len(parts) == 2:
                status = parts[1]

                if status == "PENDING":
                    pending += 1
                elif status == "DELIVERING":
                    delivering += 1
                elif status == "COMPLETED":
                    completed += 1
                elif status == "CANCELLED":
                    cancelled += 1

        print("\n===== THONG KE DON HANG =====")
        print("PENDING:", pending)
        print("DELIVERING:", delivering)
        print("COMPLETED:", completed)
        print("CANCELLED:", cancelled)
        print("Tong so don hang:", len(order_list))

    elif choice == 4:
        print("Thoat chuong trinh")
        break

    else:
        print("Lua chon khong hop le, vui long nhap lai!")