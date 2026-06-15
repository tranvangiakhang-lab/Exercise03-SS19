import logging


logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)



matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def display_matches(match_list):
    """
    Hiển thị danh sách lịch thi đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    logging.info("User viewed the match list.")

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(
        "Mã trận | Đội A | Đội B | Tỷ số | Trạng thái"
    )

    print("-" * 60)

    for match in match_list:
        try:
            print(
                f"{match['match_id']} | "
                f"{match['team_a']} | "
                f"{match['team_b']} | "
                f"{match['score_a']}-{match['score_b']} | "
                f"{match['status']}"
            )

        except KeyError as error:
            logging.error(
                f"Missing match data: {error}"
            )



def add_match(match_list):
    """
    Thêm trận đấu mới.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """

    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return


    for match in match_list:
        if match["match_id"] == match_id:
            print(
                f"Lỗi: Mã trận đấu {match_id} đã tồn tại."
            )

            logging.warning(
                f"Match ID {match_id} already exists."
            )
            return


    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()


    if not team_a or not team_b:

        print(
            "Tên đội không được để trống."
        )

        logging.warning(
            "User tried to add match with empty team name."
        )

        return


    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }


    match_list.append(new_match)


    print(
        f"Thành công: Đã thêm trận đấu {match_id}."
    )


    logging.info(
        f"Match {match_id} added successfully"
    )




def input_score(team):
    """
    Nhập điểm hợp lệ.

    Args:
        team (str): Tên đội.

    Returns:
        int: Điểm số.
    """

    while True:

        try:

            score = int(
                input(
                    f"Nhập điểm {team}: "
                )
            )


            if score < 0:

                logging.error(
                    f"Negative score input detected: {score}"
                )

                print(
                    "Điểm số phải lớn hơn hoặc bằng 0."
                )

                continue


            return score


        except ValueError as error:

            logging.error(
                f"Invalid score input. Error: {error}"
            )

            print(
                "Điểm số phải là số nguyên. Vui lòng nhập lại."
            )



def update_score(match_list):
    """
    Cập nhật tỷ số trận đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """

    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")


    match_id = input(
        "Nhập mã trận đấu cần cập nhật: "
    )


    target = None


    for match in match_list:

        if match["match_id"] == match_id:
            target = match
            break


    if target is None:

        print(
            f"Không tìm thấy trận đấu {match_id}"
        )

        logging.warning(
            f"User tried to update non-existing match {match_id}"
        )

        return


    print(
        f"Trận đấu: {target['team_a']} vs {target['team_b']}"
    )


    target["score_a"] = input_score(
        target["team_a"]
    )

    target["score_b"] = input_score(
        target["team_b"]
    )


    if (
        target["score_a"] == 0
        and target["score_b"] == 0
    ):

        confirm = input(
            "Tỷ số 0-0. Xác nhận hoàn thành? (y/n): "
        )

        if confirm.lower() == "y":
            target["status"] = "Completed"

    else:
        target["status"] = "Completed"



    print(
        "Thành công: Đã cập nhật tỷ số."
    )


    logging.info(
        f"Match {match_id} score updated successfully"
    )

def determine_winner(match):
    """
    Xác định đội thắng.

    Args:
        match (dict): Thông tin trận đấu.

    Returns:
        str: Đội thắng hoặc Draw.
    """

    if match["status"] == "Pending":
        return "Not Started"


    if match["score_a"] > match["score_b"]:
        return match["team_a"]


    if match["score_b"] > match["score_a"]:
        return match["team_b"]


    return "Draw"



def generate_report(match_list):
    """
    Tạo báo cáo giải đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """

    logging.info(
        "User generated tournament report."
    )


    print(
        "\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---"
    )


    completed = 0


    for match in match_list:

        if match["status"] == "Completed":

            completed += 1

            winner = determine_winner(match)


            print(
                f"{match['match_id']}: "
                f"{match['team_a']} "
                f"{match['score_a']}-"
                f"{match['score_b']} "
                f"{match['team_b']} | "
                f"Kết quả: {winner}"
            )


    print(
        f"Tổng số trận đã hoàn thành: {completed}"
    )


def main_menu():
    """
    Chương trình menu chính.
    """

    while True:

        print("\n==============================")
        print(
            " HỆ THỐNG QUẢN LÝ GIẢI ĐẤU "
        )
        print("==============================")

        print("1. Hiển thị lịch thi đấu")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số")
        print("4. Báo cáo thống kê")
        print("5. Thoát")


        choice = input(
            "Chọn chức năng (1-5): "
        )


        if choice == "1":
            display_matches(matches)


        elif choice == "2":
            add_match(matches)


        elif choice == "3":
            update_score(matches)


        elif choice == "4":
            generate_report(matches)


        elif choice == "5":

            logging.info(
                "System closed."
            )

            print(
                "Đã thoát chương trình."
            )

            break


        else:

            logging.warning(
                "Invalid menu choice selected"
            )

            print(
                "Lựa chọn không hợp lệ."
            )



if __name__ == "__main__":
    main_menu()