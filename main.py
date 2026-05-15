import classes

Rooms = []
Services = []

reservation = classes.CustomerReservation()

def print_the_main_page():
    print("-"*20)
    print("[1] View Rooms ")
    print("[2] View Services ")
    print("[3] Add to Reservation")
    print("[4] Remove Item from Reservation")
    print("[5] View Reservation")
    print("[6] Print Final Bill")
    print("[7] Exit")

def get_menu_choice():
    try:
        choice = int(input("Enter your selection: "))

        if choice > 7 or choice < 1: 
            print("Invalid input! Please enter a number from the menu.")

        return choice
    except ValueError:
        print("Invalid input! Please enter a number from the menu.")
    
def default_values_for_hotel_rooms_and_services():
    Rooms.append(classes.Hotel_Rooms("#100","Room 100",1000,0.15,False,"Single",False))
    Rooms.append(classes.Hotel_Rooms("#101","Room 101",1500,0.15,False,"Queen",True))
    Rooms.append(classes.Hotel_Rooms("#103","Room 103",3000,0.15,False,"King",True))
    Rooms.append(classes.Hotel_Rooms("#102","Room 102",5000,0.15,True,"Super King",False))

    Services.append(classes.Hotel_Services("#350","Spa",250,0.20,False,"1/1/2026","12:00PM",120))
    Services.append(classes.Hotel_Services("#361","Dining",350,0.20,False,"3/1/2026","2:30PM",30))
    Services.append(classes.Hotel_Services("#367","Gym",150,0.20,False,"5/2/2026","6:00PM",60))
    Services.append(classes.Hotel_Services("#370","Gym",150,0.20,False,"5/2/2026","7:00PM",60))

def View_rooms():
    print("-"*20)
    for i,room in enumerate(Rooms,start=1):
        print(f"{i}."+room.display_full_details())

def View_services():
    print("-"*20)
    for i,service in enumerate(Services,start=1):
        print(f"{i}."+service.display_full_details())

def add_to_reservation():
    try:
        id = input("Enter Id: ")

        for x in Rooms:
            if x.item_id == id and x.is_booked == False:
                x.is_booked = True
                reservation.add_item(x)
                break
            elif x.item_id == id and x.is_booked == True:
                print("Must enter an id of a free room")
                break
        else:
            for x in Services:
                if x.item_id == id and x.is_booked == False:
                    x.is_booked = True
                    reservation.add_item(x)
                    break
                elif x.item_id == id and x.is_booked == True:
                    print("Must enter an id of a service that is avaliable")
                    break
            else:
                print("Must enter an id of an avaliable room/service")
    except ValueError:
        print("Invalid id! Please enter a valid id.")

def remove_from_reservation():
    try:
        id = input("Enter Id: ")

        for x in reservation.items:
            if x.item_id == id:
                x.is_booked = False
                reservation.remove_item(x)
                break
        else:
            print("This Item Id is not in The Customer Reservations List")

    except ValueError:
        print("Invalid id! Please enter a valid id.")

def view_reservation():
    reservation.see_selected_items()

def Get_final_bill():
    reservation.print_final_folio()

def main(): #Requirement 5 (Terminal Interaction)
    default_values_for_hotel_rooms_and_services()

    print("Hotel Reservation System")

    input_choice = None

    while(True):
        print_the_main_page()
        input_choice = get_menu_choice()

        match(input_choice):
            case 1:
                View_rooms()
            case 2:
                View_services()
            case 3:
                add_to_reservation()
            case 4:
                remove_from_reservation()
            case 5:
                view_reservation()
            case 6:
                Get_final_bill()
            case 7:
                return

if __name__ == "__main__":
    main()