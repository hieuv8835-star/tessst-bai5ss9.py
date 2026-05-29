# ==========================================
# HỆ THỐNG ĐIỀU PHỐI ĐƠN HÀNG GRAB EXPRESS
# ==========================================

# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]


# ==========================================
# Hàm chuẩn hóa mã đơn hàng
# ==========================================
def normalize_order_code(order_code):
    """
    Chuẩn hóa mã đơn hàng:
    - Xóa khoảng trắng
    - Chuyển thành chữ hoa
    """
    return order_code.strip().upper()


# ==========================================
# Hàm hiển thị danh sách đơn hàng
# ==========================================
def display_orders(order_list):
    if len(order_list) == 0:
        print("\nDanh sách đơn hàng hiện đang trống.")
    else:
        print("\nDanh sách đơn hàng hiện tại:")

        for index, order in enumerate(order_list, start=1):
            print(f"{index}. {order}")


# ==========================================
# Hàm tìm đơn hàng theo mã
# ==========================================
def find_order(order_list, order_code):
    """
    Trả về:
    - index nếu tìm thấy
    - -1 nếu không tìm thấy
    """
    for index, order in enumerate(order_list):

        # Tách mã đơn hàng
        parts = order.split(" - ")

        if len(parts) == 2:
            current_order_code = parts[0]

            if current_order_code == order_code:
                return index

    return -1


# ==========================================
# Hàm gán tài xế cho đơn hàng
# ==========================================
def assign_driver(order_list):
    print("\n===== GÁN TÀI XẾ =====")

    order_code = input("Nhập mã đơn hàng cần gán tài xế: ")

    # Chuẩn hóa dữ liệu
    order_code = normalize_order_code(order_code)

    # Tìm đơn hàng
    index = find_order(order_list, order_code)

    if index == -1:
        print("Không tìm thấy mã đơn hàng.")
        return

    # Tách dữ liệu đơn hàng
    parts = order_list[index].split(" - ")
    status = parts[1]

    # Chỉ cho phép gán tài xế nếu PENDING
    if status == "PENDING":
        order_list[index] = f"{order_code} - ASSIGNED"
        print("Gán tài xế thành công!")

    else:
        print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")


# ==========================================
# Hàm cập nhật trạng thái giao hàng
# ==========================================
def update_delivery_status(order_list):
    print("\n===== CẬP NHẬT TRẠNG THÁI GIAO HÀNG =====")

    order_code = input("Nhập mã đơn hàng cần cập nhật: ")

    # Chuẩn hóa dữ liệu
    order_code = normalize_order_code(order_code)

    # Tìm đơn hàng
    index = find_order(order_list, order_code)

    if index == -1:
        print("Không tìm thấy mã đơn hàng.")
        return

    # Tách trạng thái
    parts = order_list[index].split(" - ")
    status = parts[1]

    # Xử lý cập nhật trạng thái
    if status == "ASSIGNED":
        order_list[index] = f"{order_code} - DELIVERING"
        print("Đơn hàng đã chuyển sang trạng thái DELIVERING.")

    elif status == "DELIVERING":
        order_list[index] = f"{order_code} - COMPLETED"
        print("Đơn hàng đã hoàn tất giao hàng.")

    elif status == "PENDING":
        print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")

    elif status == "COMPLETED":
        print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")

    elif status == "CANCELLED":
        print("Đơn hàng đã bị hủy, không thể cập nhật.")


# ==========================================
# Hàm hủy đơn hàng
# ==========================================
def cancel_order(order_list):
    print("\n===== HỦY ĐƠN HÀNG =====")

    order_code = input("Nhập mã đơn hàng cần hủy: ")

    # Chuẩn hóa dữ liệu
    order_code = normalize_order_code(order_code)

    # Tìm đơn hàng
    index = find_order(order_list, order_code)

    if index == -1:
        print("Không tìm thấy mã đơn hàng.")
        return

    # Tách trạng thái
    parts = order_list[index].split(" - ")
    status = parts[1]

    # Kiểm tra trạng thái trước khi hủy
    if status == "PENDING" or status == "ASSIGNED":
        order_list[index] = f"{order_code} - CANCELLED"
        print("Hủy đơn hàng thành công!")

    elif status == "DELIVERING":
        print("Đơn hàng đang được giao, không thể hủy.")

    elif status == "COMPLETED":
        print("Đơn hàng đã hoàn tất, không thể hủy.")

    elif status == "CANCELLED":
        print("Đơn hàng đã được hủy trước đó.")


# ==========================================
# CHƯƠNG TRÌNH CHÍNH
# ==========================================
while True:

    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn của bạn: "))

        # ==================================
        # Chức năng 1
        # ==================================
        if choice == 1:
            display_orders(order_list)

        # ==================================
        # Chức năng 2
        # ==================================
        elif choice == 2:
            assign_driver(order_list)

        # ==================================
        # Chức năng 3
        # ==================================
        elif choice == 3:
            update_delivery_status(order_list)

        # ==================================
        # Chức năng 4
        # ==================================
        elif choice == 4:
            cancel_order(order_list)

        # ==================================
        # Chức năng 5
        # ==================================
        elif choice == 5:
            print("Thoát chương trình")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")