"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    target = code.strip().upper()
    for person in staff:
        if person[0].strip().upper() == target:
            return person
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    norm_code = code.strip().upper()
    person = find_staff(staff, norm_code)
    if person is None:
        raise ValueError(f"Không có nhân viên {norm_code}")

    # Kiểm tra số nguyên dương trước khi cộng để bảng không bị đổi khi nhập sai
    amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    person[2] += amount
    return person


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa; không có báo ValueError("Không có nhân viên <MÃ>")."""
    norm_code = code.strip().upper()
    for idx, person in enumerate(staff):
        if person[0].strip().upper() == norm_code:
            return staff.pop(idx)
    raise ValueError(f"Không có nhân viên {norm_code}")


def ranking(staff):
    """List mới xếp doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không làm đổi thứ tự của staff."""
    # sorted() tạo list mới và sort ổn định nên giữ nguyên thứ tự khi doanh số bằng nhau
    return sorted(staff, key=lambda person: -person[2])


def best_and_worst(staff):
    """(nhân viên doanh số cao nhất, thấp nhất) tìm trong MỘT lượt duyệt, không sắp xếp; bằng nhau lấy người đứng trước.
    Bảng rỗng trả (None, None)."""
    if not staff:
        return (None, None)

    best = staff[0]
    worst = staff[0]

    # Chỉ cập nhật khi vượt hẳn (>) hoặc thấp hơn hẳn (<) để giữ người đứng trước khi bằng nhau
    for person in staff[1:]:
        if person[2] > best[2]:
            best = person
        if person[2] < worst[2]:
            worst = person

    return (best, worst)


def count_kpi(staff, threshold_text):
    """Số nhân viên có doanh số >= ngưỡng; ngưỡng sai báo ValueError("Ngưỡng KPI phải là số nguyên dương")."""
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    return sum(1 for person in staff if person[2] >= threshold)


def average_sales(staff):
    """Doanh số trung bình (số thực) hoặc None khi bảng rỗng."""
    if not staff:
        return None
    return sum(person[2] for person in staff) / len(staff)