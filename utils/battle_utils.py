import random
from utils.player_utils import find_player

def fight_monster(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return
        
    p_id = input("Nhập mã người chơi chiến đấu: ")
    idx = find_player(records, p_id)
    
    if idx == -1:
        print("Không tìm thấy người chơi!")
        return
        
    if records[idx]['hp'] <= 0:
        print("Người chơi đã gục ngã, không thể tiếp tục chiến đấu!")
        return

    monsters = [
        {"name": "Bug Python", "damage": 20, "reward_gold": 100},
        {"name": "Import Error", "damage": 35, "reward_gold": 150},
        {"name": "Module Not Found", "damage": 50, "reward_gold": 250}
    ]
    
    monster = random.choice(monsters)
    print(f">> Quái vật xuất hiện: {monster['name']}")
    print(f">> {records[idx]['name']} bị mất {monster['damage']} HP.")
    
    records[idx]['hp'] -= monster['damage']
    
    if records[idx]['hp'] > 0:
        records[idx]['gold'] += monster['reward_gold']
        print(f">> Chiến thắng! Bạn nhận được {monster['reward_gold']} vàng.")
        print(f">> HP còn lại: {records[idx]['hp']}")
    else:
        records[idx]['hp'] = 0
        print(">> Bạn đã gục ngã! Thử thách thất bại.")