"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""

from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def parse_group_size(raw_value):
    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    try:
        group_size = int(cleaned)
    except ValueError:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    if str(group_size) != cleaned.lstrip("+"):
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    if not (1 <= group_size <= 10):
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    return group_size


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            free_seats, total_seats = free_count(hall)
            print(f"Còn trống {free_seats}/{total_seats} ghế")
        elif choice == "2":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                booked_seat = book(hall, seat_input)
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            else:
                print(f"Đã đặt ghế {booked_seat}.")
        elif choice == "3":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                canceled_seat = cancel(hall, seat_input)
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            else:
                print(f"Đã hủy ghế {canceled_seat}.")
        elif choice == "4":
            size_input = input("Số người: ")
            try:
                group_size = parse_group_size(size_input)
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            else:
                block = find_block(hall, group_size)
                if block is None:
                    print("Không còn đủ ghế liền nhau")
                else:
                    start_seat, end_seat = block
                    print(f"Gợi ý: {start_seat} đến {end_seat}")
        elif choice == "5":
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5")


if __name__ == "__main__":
    main()
