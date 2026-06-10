import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    filename="tournament_app.log",
    filemode="a",
    encoding="utf-8"
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]


def display_matches(match_list):
    logging.info("User viewed the match list.")
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái")
    print("-" * 70)
    for match in match_list:
        try:
            print(f"{match['match_id']:<10} | {match['team_a']:<15} | "
                  f"{match['team_b']:<15} | {match['score_a']}-{match['score_b']:<5} | "
                  f"{match['status']}")
        except KeyError as e:
            logging.error(f"Missing data field: {e}")


def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    m_id = input("Nhập mã trận đấu: ").strip()
    if not m_id:
        print("\nMã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for m in match_list:
        if m['match_id'] == m_id:
            print(f"\nLỗi: Mã trận đấu {m_id} đã tồn tại.")
            logging.warning(f"Match ID {m_id} already exists.")
            return

    t_a = input("Nhập tên Đội A: ").strip()
    t_b = input("Nhập tên Đội B: ").strip()
    if not t_a or not t_b:
        print("\nTên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    match_list.append({
        "match_id": m_id, "team_a": t_a, "team_b": t_b,
        "score_a": 0, "score_b": 0, "status": "Pending"
    })
    print(f"\nThành công: Đã thêm trận đấu {m_id}.")
    logging.info(f"Match {m_id} added successfully")


def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    m_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for m in match_list:
        if m['match_id'] == m_id:
            target_match = m
            break

    if not target_match:
        print(f"\nKhông tìm thấy trận đấu mang mã {m_id}.")
        logging.warning(f"User tried to update non-existing match {m_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")

    while True:
        try:
            score_a = int(input("Nhập điểm Đội A: "))
            if score_a < 0:
                print("\nĐiểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_a}")
                continue
            break
        except ValueError as e:
            print("\nĐiểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

    while True:
        try:
            score_b = int(input("Nhập điểm Đội B: "))
            if score_b < 0:
                print("\nĐiểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_b}")
                continue
            break
        except ValueError as e:
            print("\nĐiểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

    is_completed = True
    if score_a == 0 and score_b == 0:
        while True:
            confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
            if confirm == 'y':
                is_completed = True
                break
            elif confirm == 'n':
                is_completed = False
                break
            else:
                print("Vui lòng chỉ nhập 'y' hoặc 'n'.")

    target_match['score_a'] = score_a
    target_match['score_b'] = score_b
    target_match['status'] = "Completed" if is_completed else "Pending"
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {m_id}.")
    logging.info(f"Match {m_id} score updated successfully")


def determine_winner(match):
    if match.get("status") == "Pending":
        return "Not Started"
    
    s_a = match.get("score_a", 0)
    s_b = match.get("score_b", 0)
    
    if s_a > s_b:
        return match.get("team_a")
    elif s_b > s_a:
        return match.get("team_b")
    else:
        return "Draw"


def generate_report(match_list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0
    for m in match_list:
        if m.get("status") == "Completed":
            winner = determine_winner(m)
            print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}")
            completed_count += 1
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")


if __name__ == "__main__":
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            logging.info("System shutting down. Program exited.")
            print("\nTạm biệt!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")
            logging.warning("Invalid menu choice selected")