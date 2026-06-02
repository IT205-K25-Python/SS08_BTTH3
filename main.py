sender_name = ""
sender_phone = ""
receiver_name = ""
receiver_phone = ""
note = ""
order_code = ""

while True:

    print("=== Hệ thống quản lý đơn hàng Grab Express ===")
    print("1. Nhập dữ liệu đơn hàng")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:

        case "1":

            sender_name = input("Nhập tên người gửi: ")
            sender_phone = input("Nhập số điện thoại người gửi: ")
            pickup_address = input("Nhập địa chỉ lấy hàng: ")

            receiver_name = input("Nhập tên người nhận: ")
            receiver_phone = input("Nhập số điện thoại người nhận: ")
            delivery_address = input("Nhập địa chỉ giao hàng: ")

            note = input("Nhập ghi chú giao hàng: ")

            if sender_name.strip() == "":
                print("Tên người gửi không được bỏ trống")
                continue

            if receiver_name.strip() == "":
                print("Tên người nhận không được bỏ trống")
                continue

            if note.strip() == "":
                print("Ghi chú giao hàng không được bỏ trống")
                continue

            print(f"Tên người gửi: {sender_name.strip().title()}")

            print(f"Tên người nhận: {receiver_name.strip().title()}")

            print(f"Địa chỉ lấy hàng: {pickup_address.strip()}")

            print(f"Địa chỉ giao hàng: {delivery_address.strip()}")

            print(f"Ghi chú: {note.strip()}")

            print(f"Độ dài ghi chú: {len(note.strip())}")

            count_space = note.strip().count(" ")

            print(f"Số lượng từ: {count_space + 1}")

            print(f"Ghi chú chữ thường: {note.lower()}")

            print(f"Ghi chú chữ hoa: {note.upper()}")

        case "2":

            order_code = input("Nhập mã đơn hàng: ")

            print(f"Mã đơn hàng ban đầu: {order_code}")

            order_code = order_code.strip()

            order_code = order_code.upper()

            order_code = order_code.replace(" ", "-")

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code

            print(f"Mã đơn hàng chuẩn hóa: {order_code}")

        case "3":

            if sender_phone == "" or receiver_phone == "":
                print("Chưa có số điện thoại")
                continue

            if len(sender_phone) != 10:
                print("Số điện thoại người gửi không hợp lệ")

            elif len(receiver_phone) != 10:
                print("Số điện thoại người nhận không hợp lệ")

            else:

                hide_sender = (
                    sender_phone[0]
                    + sender_phone[1]
                    + sender_phone[2]
                    + "*****"
                    + sender_phone[8]
                    + sender_phone[9]
                )

                hide_receiver = (
                    receiver_phone[0]
                    + receiver_phone[1]
                    + receiver_phone[2]
                    + "*****"
                    + receiver_phone[8]
                    + receiver_phone[9]
                )

                print(f"SĐT người gửi: {hide_sender}")

                print(f"SĐT người nhận: {hide_receiver}")

        case "4":

            if note == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")

            else:

                find_word = input("Nhập từ khóa cần tìm: ")

                replace_word = input("Nhập từ khóa thay thế: ")

                count_word = note.count(find_word)

                if count_word > 0:

                    note = note.replace(
                        find_word,
                        replace_word
                    )

                    print(f"Số lần xuất hiện: {count_word}")

                    print(f"Ghi chú sau khi thay thế: {note}")

                else:
                    print("Không tìm thấy từ khóa")

        case "5":

            print("Thoát chương trình")
            break

        case _:

            print("Lựa chọn không hợp lệ")