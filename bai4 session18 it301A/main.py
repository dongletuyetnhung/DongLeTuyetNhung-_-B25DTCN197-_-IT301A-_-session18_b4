
"""Chương trình menu thứ tự lên máy bay Vietjet Air."""

from len_may_bay import (
    make_passengers,
    check_in,
    boarding_order,
    board
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu chính của chương trình."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            ordered_passengers = boarding_order(passengers)

            if not ordered_passengers:
                print("Không còn khách chờ")
            else:
                for index, passenger in enumerate(
                    ordered_passengers, start=1
                ):
                    ticket, group, seat = passenger
                    print(
                        f"{index}. {ticket} | {group} | ghế {seat}"
                    )

        elif choice == "2":
            ticket = input("Mã vé: ")
            group = input(
                "Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): "
            )
            seat = input("Ghế: ")

            try:
                normalized_ticket = check_in(
                    passengers, ticket, group, seat
                )
                print(f"Đã check-in {normalized_ticket}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            k_text = input("Số khách cần mời: ")

            try:
                invited_tickets = board(passengers, k_text)
                print(
                    "Mời lên máy bay: " + ", ".join(invited_tickets)
                )
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print(
                f"Còn {len(passengers)} khách chờ. Tạm biệt!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
            )


if __name__ == "__main__":
    main()
