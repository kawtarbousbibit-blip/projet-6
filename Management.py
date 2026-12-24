
from Data import rooms
#Task1:add room
# Task 1: Add a new room
def add_room(room):
    for r in rooms:
        if r["room_number"] == room["room_number"]:
            print("Room already exists")
            return
    if room["capacity"] <= 0 or room["price_per_night"] <= 0:
        print("Invalid information")
        return
    rooms.append(room)
    print("Room added successfully")
     




#Task2:delete room 
def delete_room(room_number):
    for i in rooms :     
        if i["room_number"]==room_number :
            rooms.remove(i)
            print("room deleted successfully")
            return
    print("room not found")




#Task3:Update room status
def update_room(room_number,status):
    if status not in ["disponible","occupee"]:
        print("Information Invalide")
        return
    for c in rooms:
        if c["room_number"]==room_number:
            c["status"]=status
            print("status updated successfully")
            return
    print("room not found")




