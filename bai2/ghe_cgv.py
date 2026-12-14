"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ").
    """
    if (
        type(rows) is not int
        or type(cols) is not int
        or not (1 <= rows <= 26)
        or not (1 <= cols <= 30)
    ):
        raise ValueError("Kích thước phòng không hợp lệ")

    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu").
    """
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    cleaned = text.strip().upper()
    if len(cleaned) < 2:
        raise ValueError("Ghế không hợp lệ")

    row_char = cleaned[0]
    col_part = cleaned[1:]

    if not ("A" <= row_char <= "Z") or not col_part.isdigit():
        raise ValueError("Ghế không hợp lệ")

    col_num = int(col_part)
    if col_num < 1:
        raise ValueError("Ghế ngoài phòng chiếu")

    row_idx = ord(row_char) - ord("A")
    col_idx = col_num - 1

    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0

    if row_idx < 0 or row_idx >= num_rows or col_idx < 0 or col_idx >= num_cols:
        raise ValueError("Ghế ngoài phòng chiếu")

    return (row_idx, col_idx)


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row_idx, col_idx = parse_seat(hall, text)
    canonical_seat = f"{chr(ord('A') + row_idx)}{col_idx + 1}"

    if hall[row_idx][col_idx] == "X":
        raise ValueError(f"Ghế {canonical_seat} đã có người đặt")

    hall[row_idx][col_idx] = "X"
    return canonical_seat


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row_idx, col_idx = parse_seat(hall, text)
    canonical_seat = f"{chr(ord('A') + row_idx)}{col_idx + 1}"

    if hall[row_idx][col_idx] == ".":
        raise ValueError(f"Ghế {canonical_seat} chưa được đặt")

    hall[row_idx][col_idx] = "."
    return canonical_seat


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    total_seats = 0
    empty_seats = 0

    for row in hall:
        total_seats += len(row)
        for seat in row:
            if seat == ".":
                empty_seats += 1

    return (empty_seats, total_seats)


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if type(k) is not int or k < 1:
        return None

    for row_idx, row in enumerate(hall):
        streak = 0
        row_label = chr(ord("A") + row_idx)

        for col_idx, seat in enumerate(row):
            if seat == ".":
                streak += 1
                if streak == k:
                    start_col_idx = col_idx - k + 1
                    start_seat = f"{row_label}{start_col_idx + 1}"
                    end_seat = f"{row_label}{col_idx + 1}"
                    return (start_seat, end_seat)
            else:
                streak = 0

    return None
