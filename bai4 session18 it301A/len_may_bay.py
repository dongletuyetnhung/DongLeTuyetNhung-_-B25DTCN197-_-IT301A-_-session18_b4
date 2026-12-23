
"""Thứ tự lên máy bay của Vietjet Air."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu theo thứ tự check-in."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"]
    ]


def parse_seat(text):
    """Kiểm tra và chuẩn hóa ghế, trả về hàng và chữ ghế."""
    seat = text.strip().upper()

    if len(seat) < 2 or len(seat) > 3:
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    row_text = seat[:-1]
    seat_letter = seat[-1]

    if not row_text.isdigit() or seat_letter not in "ABCDEF":
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    row_number = int(row_text)

    if row_number < 1 or row_number > 40:
        raise ValueError(
            "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
        )

    return row_number, seat_letter


def group_rank(name):
    """Trả về thứ tự ưu tiên của nhóm hành khách."""
    normalized_name = name.strip().casefold()

    for index, group in enumerate(GROUPS):
        if normalized_name == group.casefold():
            return index

    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Kiểm tra dữ liệu và thêm hành khách vào danh sách chờ."""
    normalized_ticket = ticket.strip().upper()

    if (
        len(normalized_ticket) != 6
        or not normalized_ticket.startswith("VJ")
        or not normalized_ticket[2:].isdigit()
    ):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0].upper() == normalized_ticket:
            raise ValueError(
                f"Hành khách đã check-in: {normalized_ticket}"
            )

    group_index = group_rank(group)
    normalized_group = GROUPS[group_index]

    row_number, seat_letter = parse_seat(seat)
    normalized_seat = f"{row_number}{seat_letter}"

    for passenger in passengers:
        if passenger[2].upper() == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([
        normalized_ticket,
        normalized_group,
        normalized_seat
    ])

    return normalized_ticket


def passenger_key(passenger):
    """Tạo khóa so sánh theo nhóm, hàng ghế và chữ ghế."""
    group_index = group_rank(passenger[1])
    row_number, seat_letter = parse_seat(passenger[2])

    return group_index, -row_number, seat_letter


def boarding_order(passengers):
    """Trả về danh sách mới đã sắp xếp bằng Insertion Sort."""
    result = [passenger[:] for passenger in passengers]

    for index in range(1, len(result)):
        current_passenger = result[index]
        current_key = passenger_key(current_passenger)
        position = index - 1

        while (
            position >= 0
            and passenger_key(result[position]) > current_key
        ):
            result[position + 1] = result[position]
            position -= 1

        result[position + 1] = current_passenger

    return result


def board(passengers, k_text):
    """Mời k khách đầu tiên và xóa họ khỏi danh sách chờ."""
    number_waiting = len(passengers)

    try:
        number_to_board = int(k_text.strip())
    except (ValueError, AttributeError):
        raise ValueError(
            f"Số khách phải từ 1 đến {number_waiting}"
        )

    if number_to_board < 1 or number_to_board > number_waiting:
        raise ValueError(
            f"Số khách phải từ 1 đến {number_waiting}"
        )

    ordered_passengers = boarding_order(passengers)
    invited_passengers = ordered_passengers[:number_to_board]

    invited_tickets = [
        passenger[0] for passenger in invited_passengers
    ]

    
    remaining_passengers = [
        passenger for passenger in passengers
        if passenger[0] not in invited_tickets
    ]

    passengers[:] = remaining_passengers

    return invited_tickets
