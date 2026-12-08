"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


# Kiểm tra giá trị chuỗi không rỗng sau khi bỏ khoảng trắng hai đầu
def validate_non_empty(value, message: str):
    if not isinstance(value, str):
        raise ValueError(message)
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(message)
    return cleaned


def validate_non_negative_integer(value) -> int:
    """Kiểm tra một giá trị là số nguyên không âm (không nhận bool)."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    return value


def validate_cod(cod_text: str) -> int:
    """Kiểm tra chuỗi tiền thu hộ phải là số nguyên không âm."""
    if not isinstance(cod_text, str):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    cleaned = cod_text.strip()
    if not cleaned.isdecimal():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    return validate_non_negative_integer(int(cleaned))


def validate_order_code(orders, code):
    """Chuẩn hóa mã đơn và báo lỗi nếu mã trống hoặc đã tồn tại."""
    clean_code = validate_non_empty(code, "Mã đơn không được để trống").upper()
    if find_order(orders, clean_code)[0] is not None:
        raise ValueError(f"Mã đơn {clean_code} đã tồn tại")
    return clean_code


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [item[:] for item in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    count = len(orders)
    total = sum(order[3] for order in orders)
    return count, total


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    target_code = str(code).strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1
        if str(order[0]).strip().upper() == target_code:
            return order, comparisons
    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    clean_code = validate_order_code(orders, code)
    clean_name = validate_non_empty(name, "Người nhận không được để trống")
    clean_district = validate_non_empty(district, "Quận không được để trống")
    clean_cod = validate_cod(cod_text)

    new_order = [clean_code, clean_name, clean_district, clean_cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    target_district = validate_non_empty(district, "Quận không được để trống").lower()
    return sum(1 for order in orders if str(order[2]).strip().lower() == target_district)