def find_player(records, player_id):
    if not records:
        return -1
        
    clean_id = str(player_id).strip().upper()
    for idx, player in enumerate(records):
        if player["player_id"] == clean_id:
            return idx
            
    return -1