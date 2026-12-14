"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    value = parse_integer(input(prompt))
    if value is None:
        raise ValueError("Vị trí phải là số nguyên")
    return value


def parse_integer(raw_value):
    """Trả về số nguyên nếu chuỗi hợp lệ, nếu không trả về None."""
    value = raw_value.strip()
    if not value:
        return None
    digits = value[1:] if value[0] in "+-" else value
    if not digits or not digits.isdecimal():
        return None
    return int(value)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        raw_choice = input("Chọn chức năng (1-5): ").strip()
        choice = parse_integer(raw_choice)
        if choice is None:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        match choice:
            case 1:
                if route:
                    stops = []
                    for index, stop in enumerate(route, start=1):
                        stops.append(f"{index}. {stop}")
                    print(" -> ".join(stops))
                else:
                    print("Lộ trình hiện đang trống.")
            case 2:
                pos = parse_integer(input("Vị trí chèn: "))
                if pos is None:
                    print("Lỗi: Vị trí phải là số nguyên")
                    continue
                name = input("Tên điểm dừng: ")
                if pos < 1 or pos > len(route) + 1:
                    print(f"Lỗi: Vị trí phải từ 1 đến {len(route) + 1}")
                    continue
                clean_name = name.strip()
                if not clean_name or len(clean_name) > 40:
                    print("Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự")
                    continue
                shifts = insert_stop(route, pos, clean_name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            case 3:
                pos = parse_integer(input("Vị trí xóa: "))
                if pos is None:
                    print("Lỗi: Vị trí phải là số nguyên")
                    continue
                if pos < 1 or pos > len(route):
                    print(f"Lỗi: Vị trí phải từ 1 đến {len(route)}")
                    continue
                name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifts} điểm).")
            case 4:
                print("1. Đảo ngược lộ trình")
                print("2. Bắt đầu từ điểm thứ k")
                raw_reorder_choice = input("Chọn cách sắp lại (1-2): ").strip()
                reorder_choice = parse_integer(raw_reorder_choice)
                if reorder_choice is None:
                    print("Lựa chọn không hợp lệ.")
                    continue

                match reorder_choice:
                    case 1:
                        swaps = reverse_route(route)
                        print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
                    case 2:
                        k = parse_integer(input("Bắt đầu từ điểm thứ k: "))
                        if k is None:
                            print("Lỗi: Vị trí phải là số nguyên")
                            continue
                        if k < 1 or k > len(route):
                            print(f"Lỗi: Vị trí phải từ 1 đến {len(route)}")
                            continue
                        swaps = rotate_route(route, k)
                        print(f"Đã xoay ({swaps} lần đổi chỗ).")
                    case _:
                        print("Lựa chọn không hợp lệ.")
            case 5:
                print("Chúc tài xế giao hàng thuận lợi!")
                return
            case _:
                print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
