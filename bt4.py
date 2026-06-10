import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def display_roster(roster_list):
    print("\n--- ĐỘI HÌNH ---")

    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return

    logging.info("Coach viewed the team roster.")

    for player in roster_list:
        status = player.get("status", "Unknown")

        name = player["name"]

        if status == "Benched":
            name += " [DỰ BỊ]"

        print(
            player["player_id"],
            name,
            player["role"],
            player.get("salary", 0),
            status
        )


def sign_player(roster_list):
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    for player in roster_list:
        if player["player_id"] == player_id:
            print("Mã tuyển thủ đã tồn tại.")

            logging.warning(
                f"Duplicate player ID {player_id}"
            )
            return

    name = input("Tên tuyển thủ: ")
    role = input("Vị trí: ")

    while True:
        try:
            salary = float(input("Lương: "))

            if salary <= 0:
                print("Lương phải lớn hơn 0")
                continue

            break

        except ValueError:
            print("Lương phải là số")

            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

    roster_list.append({
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    })

    logging.info(
        f"Signed new player {name} with salary {salary}"
    )

    print("Chiêu mộ thành công")


def calculate_actual_pay(player):
    if player["status"] == "Benched":
        return player["salary"] * 0.5

    return player["salary"]


def generate_payroll_report(roster_list):
    total = 0

    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")

    try:
        for player in roster_list:

            actual_pay = calculate_actual_pay(player)

            print(
                player["player_id"],
                player["name"],
                actual_pay
            )

            total += actual_pay

    except KeyError as error:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")

        logging.error(
            f"Missing key while generating payroll report: {error}"
        )

    print("Tổng quỹ lương:", total)

    logging.info(
        f"Generated monthly payroll report. Total: {total}"
    )


while True:
    print("\n1. Xem đội hình")
    print("2. Chiêu mộ")
    print("3. Báo cáo lương")
    print("4. Thoát")

    choice = input("Chọn: ")

    if choice == "1":
        display_roster(roster)

    elif choice == "2":
        sign_player(roster)

    elif choice == "3":
        generate_payroll_report(roster)

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")