"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders,money,format_order,total_cod,find_order,add_order,count_by_district,validate_non_empty,validate_cod,validate_order_code,

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def parse_menu_choice(raw_choice: str) -> int:
    """Kiểm tra lựa chọn menu hợp lệ từ 1 đến 5."""
    cleaned = raw_choice.strip()
    if not cleaned.isdigit():
        raise ValueError("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    choice = int(cleaned)
    if choice < 1 or choice > 5:
        raise ValueError("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    return choice


def prompt_validated(prompt, validator):
    """Đọc lại cùng một trường cho đến khi dữ liệu hợp lệ."""
    while True:
        value = input(prompt)
        try:
            validator(value)
        except ValueError as exc:
            print(f"Lỗi: {exc}")
        else:
            return value


def show_orders(orders):
    """Chức năng 1: in danh sách có số thứ tự và dòng tổng; danh sách rỗng in "Danh sách đơn đang trống."."""
    if not orders:
        print("Danh sách đơn đang trống.")
        return

    for index, order in enumerate(orders, start=1):
        print(f"{index}. {format_order(order)}")

    count, total = total_cod(orders)
    print(f"Tổng: {count} đơn, thu hộ {money(total)}")

def add_menu(orders):
    """Chức năng 2: hỏi mã, người nhận, quận, tiền thu hộ; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = prompt_validated(
        "Nhập mã đơn: ", lambda value: validate_order_code(orders, value)
    )
    name = prompt_validated(
        "Nhập người nhận: ",
        lambda value: validate_non_empty(value, "Người nhận không được để trống"),
    )
    district = prompt_validated(
        "Nhập quận: ",
        lambda value: validate_non_empty(value, "Quận không được để trống"),
    )
    cod_text = prompt_validated("Nhập tiền thu hộ: ", validate_cod)
    new_order = add_order(orders, code, name, district, cod_text)

    print(f"Đã thêm đơn {new_order[0]}. Hiện có {len(orders)} đơn.")


def find_menu(orders):
    """Chức năng 3: hỏi mã đơn, in đơn tìm thấy hoặc thông báo không tìm thấy, kèm số mã đã so sánh."""
    code = input("Nhập mã đơn: ")
    found_order, comparisons = find_order(orders, code)

    if found_order is not None:
        print(f"Tìm thấy: {format_order(found_order)} (đã so sánh {comparisons} mã).")
    else:
        print(f"Không tìm thấy đơn {code.strip().upper()} (đã so sánh {comparisons} mã).")


def district_menu(orders):
    """Chức năng 4: hỏi tên quận, in số đơn; tên trống in "Lỗi: Quận không được để trống"."""
    district = input("Nhập tên quận: ")

    try:
        count = count_by_district(orders, district)
    except ValueError as exc:
        print(f"Lỗi: {exc}")
        return
    print(f"Quận {district.strip()} có {count} đơn.")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()

    while True:
        show_menu()
        raw_choice = input("Chọn chức năng (1-5): ")

        try:
            choice = parse_menu_choice(raw_choice)
        except ValueError as exc:
            print(exc)
            continue

        if choice == 1:
            show_orders(orders)
        elif choice == 2:
            add_menu(orders)
        elif choice == 3:
            find_menu(orders)
        elif choice == 4:
            district_menu(orders)
        elif choice == 5:
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()