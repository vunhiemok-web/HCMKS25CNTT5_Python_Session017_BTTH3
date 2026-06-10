import itertools

# Khai báo biến toàn cục
teams_list = []
match_schedule = []

# Chức năng 1: Nhập danh sách đội tuyển
def input_teams():
    global teams_list
    print("\n--- NHẬP DANH SÁCH ---")
    input_str = input("Nhập các đội (cách nhau bởi dấu phẩy): ").strip()
    
    if not input_str:
        print("Lỗi: Chưa nhập đội nào!")
        return
    
    # Xử lý chuỗi và chuyển thành list
    teams = input_str.split(',')
    # List comprehension + strip + upper + loại bỏ trùng
    temp_list = [team.strip().upper() for team in teams if team.strip()]
    teams_list = list(dict.fromkeys(temp_list))  # giữ thứ tự, loại trùng
    
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")


# Chức năng 2: Tạo lịch thi đấu bằng combinations
def create_schedule():
    global match_schedule
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
    
    # Sử dụng itertools.combinations (không dùng 2 vòng for lồng nhau)
    combinations = list(itertools.combinations(teams_list, 2))
    
    match_schedule.clear()  # reset lịch cũ
    
    for i, (team_a, team_b) in enumerate(combinations, 1):
        match_str = f"{team_a} vs {team_b}"
        match_schedule.append(match_str)
        print(f"{i}. {match_str}")
    
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")


# Hàm hỗ trợ lấy 3 ký tự đầu và padding bằng X
def get_team_code(team_name):
    code = team_name[:3]  # lấy tối đa 3 ký tự
    # Padding nếu ít hơn 3 ký tự
    if len(code) < 3:
        code = f"{code:X<3}"
    return code


# Chức năng 3: Tạo mã trận đấu
def generate_match_ids():
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID (Chức năng 2).")
        return
    
    for i, match in enumerate(match_schedule, 1):
        # Tách 2 đội
        teams = match.split(" vs ")
        team_a = teams[0]
        team_b = teams[1]
        
        code_a = get_team_code(team_a)
        code_b = get_team_code(team_b)
        
        match_id = f"M{i:02d}-{code_a}-{code_b}"
        print(f"Trận {i} ({match}) -> ID: {match_id}")


# Menu chính
def main():
    global teams_list, match_schedule
    
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case "1":
                input_teams()
            case "2":
                create_schedule()
            case "3":
                generate_match_ids()
            case "4":
                print("Đã đóng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1-4.")


# Chạy chương trình
if __name__ == "__main__":
    main()