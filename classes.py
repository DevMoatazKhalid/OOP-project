from abc import ABC, abstractmethod

class bookableHotelItem(ABC): #Requirement 1 (The Blueprint)
    def __init__(self, item_id, name, base_price,is_booked):
        self._item_id = item_id
        self._name = name
        self._base_price = base_price 
        self._is_booked = is_booked

    @property #Requirement 3 (Data Protection)
    def base_price(self):
        return self._base_price
    
    @property #Requirement 3 (Data Protection)
    def item_id(self):
        return self._item_id
    
    @property #Requirement 3 (Data Protection)
    def name(self):
        return self._name

    
    @property #Requirement 3 (Data Protection)
    def is_booked(self):
        return self._is_booked

    @is_booked.setter #Requirement 3 (Data Protection)
    def is_booked(self, value):
        if value not in [True,False]:
            raise ValueError("is_booked can only be free or booked.")
        self._is_booked = value

    @abstractmethod
    def calculate_item_cost(self):
        pass

    @abstractmethod
    def display_full_details(self):
        pass

    @abstractmethod
    def display_basic_details(self):
        pass

class Hotel_Rooms(bookableHotelItem): #Requirement 2 (Specialization)
    def __init__(self, item_id, name, base_price,additional_fees,is_booked, bed_size,is_smoking_allowed):
        super().__init__(item_id, name, base_price,is_booked)
        self._additional_fees = additional_fees
        self._bed_size = bed_size
        self._is_smoking_allowed = is_smoking_allowed

    def calculate_item_cost(self):
        return self.base_price * (1 + self._additional_fees)  # 15% City Tax

    def display_full_details(self):
        return f"[Room] {self.name}/{self.item_id} (is booked :{self.is_booked}) (bed size: {self._bed_size}) (is Smoking allowed: {self._is_smoking_allowed}) - (${self.base_price}+{self._additional_fees*100}%) /night"

    def display_basic_details(self):
        return f"[Room] {self.name}/{self.item_id} - (${self.base_price}+{self._additional_fees*100}%) /night"

class Hotel_Services(bookableHotelItem): #Requirement 2 (Specialization)
    def __init__(self, item_id, name, base_price,additional_fees,is_booked,date,start_time, duration):
        super().__init__(item_id, name, base_price,is_booked)
        self._additional_fees = additional_fees
        self._date = date
        self._start_time = start_time
        self._duration = duration

    def calculate_item_cost(self):
        return self.base_price * (1 + self._additional_fees)  # 20% Gratuity

    def display_full_details(self):
        return f"[Service] {self.name}/{self.item_id} (is booked :{self.is_booked}) (Date:{self._date} Start at:{self._start_time} for {self._duration} mins) - ${self.base_price}+{self._additional_fees*100}%"
        
    def display_basic_details(self):
        return f"[Service] {self.name}/{self.item_id} (Date:{self._date} Start at:{self._start_time} for {self._duration} mins) - ${self.base_price}+{self._additional_fees*100}%"

class CustomerReservation: #Requirement 4 (Smart Behavior)
    def __init__(self):
        self._items = []

    @property
    def items(self):
        return self._items.copy()

    def add_item(self, item):
        self._items.append(item)
        print(f"Added ({item.name}/{item.item_id}) to reservation.")

    def remove_item(self,item):
        self._items.remove(item)
        print(f"({item.name}/{item.item_id}) was removed from reservation.")

    def see_selected_items(self):
        if not self._items:
            print("\nYou did not select any items!")
            return
        
        print("\n--- Current Reservation Items ---")
        for i,item in enumerate(self._items,start=1):
            print(f"{i}."+item.display_basic_details())

    def print_final_folio(self):
        if not self._items:
            print("\nYour reservation is empty!")
            return

        print("\n" + "="*40)
        print("          GRAND PLAZA HOTEL           ")
        print("            FINAL FOLIO               ")
        print("="*40)
        
        grand_total = 0
        for item in self._items:
            # Polymorphism in action: item acts differently based on its type
            final_cost = item.calculate_item_cost()
            grand_total += final_cost
            print(f"{item.name:<25} ${final_cost:>10.2f}")
        
        print("-" * 40)
        print(f"{'TOTAL DUE:':<25} ${grand_total:>10.2f}")
        print("="*40)
        print("Thank you for staying with us!\n")