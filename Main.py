from Management import add_room, delete_room,update_room
from Display import search_room,display_most_expensive_room,display_rooms,display_top_room_type
from Data import rooms,save_rooms
# Menu
def display_menu():
    print("1. Add room")
    print("2. Delete room")
    print("3. Search room")
    print("4. Display most expensive room")
    print("5. Display all rooms")
    print("6. Update room status")
    print("7. Display top room type")
    print("0. Exit")
while True:
    display_menu()
    choice=input("taper your choice:")
    if choice == "1":
          room = {}
          room["room_number"] = int(input("Room number: "))
          room["room_type"] = input("Room type: ")
          room["capacity"] = int(input("Capacity: "))
          room["price_per_night"] = float(input("Price per night: "))
          room["status"] = input("Status: ")
          add_room(room)
    elif choice == "2":
        room_number = int(input("Room number: "))
        delete_room(room_number)

    elif choice == "3":
        room_number = int(input("Room number: "))
        search_room(room_number)

    elif choice == "4":
        display_most_expensive_room()

    elif choice == "5":
        display_rooms()

    elif choice == "6":
        room_number = int(input("Room number: "))
        status = input("New status: ")
        update_room(room_number, status)

    elif choice == "7":
        display_top_room_type()

    elif choice == "0":
        save_rooms()
        print("Goodbye")
        break

    else:
        print("Invalid choice")