def display_players(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return
        
    print("--- DANH SÁCH NGƯỜI CHƠI ---")
    for p in records:
        hp = p['hp']
        if hp <= 0:
            status = "Đã gục ngã"
        elif hp < 50:
            status = "Nguy hiểm"
        elif hp < 100:
            status = "Ổn định"
        else:
            status = "Sung sức"
            
        print(f"Mã: {p['player_id']} | Tên: {p['name']} | HP: {hp} | Mana: {p['mana']} | Gold: {p['gold']} | Level: {p['level']} | Trạng thái: {status}")
    print("-" * 30)

def show_leaderboard(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return
        
    sorted_players = sorted(records, key=lambda x: (x['level'], x['gold'], x['hp']), reverse=True)
    
    print("--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")
    for idx, p in enumerate(sorted_players, 1):
        print(f"{idx}. {p['name']} | Level: {p['level']} | Gold: {p['gold']} | HP: {p['hp']}")
    print("-" * 32)