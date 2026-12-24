rooms=[
    {
            "room_number":40,
              "room_type":"simple",
              "capacity":1,
              "price_per_night":200,
              "status":"disponible"
    },
    {
             "room_number":20,
             "room_type":"double",
             "capacity":2,
             "price_per_night":400,
             "status":"occupee"
    },
    {
             "room_number":65,
             "room_type":"suite",
             "capacity":4,
             "price_per_night":800,
             "status":"disponible"
    }
     ]

def save_rooms():
    with open("rooms.txt", "w") as f:
        for room in rooms:
            f.write(str(room) + "\n")