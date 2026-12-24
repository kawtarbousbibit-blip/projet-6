from Data import rooms 
 #task4:search room 
def search_room(room_number):
    for c in rooms :
        if c["room_number"]==room_number:
            print(c)
            return
    print("room not found")

#task5:display most expensive room
def display_most_expensive_room():
    max_price=0
    for r in rooms :
        if r["price_per_night"] > max_price:
          max_price=r["price_per_night"]
          room=r
    print(room)



#task6:display rooms
def display_rooms():
    for r in rooms :
        print(r)


# Task 7 : Display top room type
def display_top_room_type():
    simple = 0
    double = 0
    suite = 0

    for r in rooms:
        if r["room_type"] == "simple":
            simple = simple + 1
        elif r["room_type"] == "double":
            double = double + 1
        elif r["room_type"] == "suite":
            suite = suite + 1

    if simple >= double and simple >= suite:
        print("simple")
    elif double >= simple and double >= suite:
        print("double")
    else:
        print("suite")

