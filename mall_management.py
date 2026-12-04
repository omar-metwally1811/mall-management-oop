class MallEntity:
    def __init__(self, entity_id, name):
        self.entity_id = entity_id
        self.name = name

    def display_details(self):
        print(f"Entity ID: {self.entity_id}")
        print(f"Name: {self.name}")
#---------------------------------------------------
class Store(MallEntity):
    def __init__(self, entity_id, name, store_type):
        super().__init__(entity_id, name)
        self.store_type = store_type

    def display_details(self):
        super().display_details()
        print(f"Store Type: {self.store_type}")
#---------------------------------------------------
class Restaurant(MallEntity):
    def __init__(self, entity_id, name, cuisine):
        super().__init__(entity_id, name)
        self.cuisine = cuisine

    def display_details(self):
        super().display_details()
        print(f"Cuisine: {self.cuisine}")
#---------------------------------------------------
class Cinema(MallEntity):
    def __init__(self, entity_id, name, num_rooms):
        super().__init__(entity_id, name)
        self.num_rooms = num_rooms

    def display_details(self):
        super().display_details()
        print(f"Number of Rooms: {self.num_rooms}")
#---------------------------------------------------
class ParkingSpace(MallEntity):
    def __init__(self, entity_id, name, location):
        super().__init__(entity_id, name)
        self.location = location

    def display_details(self):
        super().display_details()
        print(f"Location: {self.location}")
#---------------------------------------------------
class FoodCourt(MallEntity):
    def __init__(self, entity_id, name, theme):
        super().__init__(entity_id, name)
        self.theme = theme

    def display_details(self):
        super().display_details()
        print(f"Theme: {self.theme}")
#---------------------------------------------------
class Booth(MallEntity):
    def __init__(self, entity_id, name, booth_type):
        super().__init__(entity_id, name)
        self.booth_type = booth_type

    def display_details(self):
        super().display_details()
        print(f"Booth Type: {self.booth_type}")
#---------------------------------------------------
def read_int(prompt):
    """Ask until the user types a whole number."""
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Please enter a whole number.")

def add_record(entities):
    print("\nSelect entity type:")
    print("1. Store")
    print("2. Restaurant")
    print("3. Cinema")
    print("4. Parking Space")
    print("5. Food Court")
    print("6. Booth")
    entity_type = read_int("Enter choice: ")
    if entity_type not in range(1, 7):
        print("Invalid entity type.")
        return
    entity_id = input("Enter Entity ID: ")
    if any(entity.entity_id == entity_id for entity in entities):
        print("An entity with this ID already exists.")
        return
    name = input("Enter Entity Name: ")

    if entity_type == 1:
        store_type = input("Enter Store Type: ")
        entities.append(Store(entity_id, name, store_type))
    elif entity_type == 2:
        cuisine = input("Enter Cuisine: ")
        entities.append(Restaurant(entity_id, name, cuisine))
    elif entity_type == 3:
        num_rooms = read_int("Enter Number of Rooms: ")
        entities.append(Cinema(entity_id, name, num_rooms))
    elif entity_type == 4:
        location = input("Enter Location: ")
        entities.append(ParkingSpace(entity_id, name, location))
    elif entity_type == 5:
        theme = input("Enter Food Court Theme: ")
        entities.append(FoodCourt(entity_id, name, theme))
    elif entity_type == 6:
        booth_type = input("Enter Booth Type: ")
        entities.append(Booth(entity_id, name, booth_type))
    else:
        print("Invalid entity type.")

def display_all_records(entities):
    if not entities:
        print("No records found.")
    else:
        for entity in entities:
            entity.display_details()
            print("-" * 20)

def search_record_by_id(entities):
    search_id = input("Enter entity ID to search: ")
    for entity in entities:
        if entity.entity_id == search_id:
            entity.display_details()
            return
    print("Record not found.")

def update_record(entities):
    update_id = input("Enter entity ID to update: ")
    for i, entity in enumerate(entities):
        if entity.entity_id == update_id:
            if isinstance(entity, Store):
                store_type = input("Enter new Store Type: ")
                entity.store_type = store_type
            elif isinstance(entity, Restaurant):
                cuisine = input("Enter new Cuisine: ")
                entity.cuisine = cuisine
            elif isinstance(entity, Cinema):
                num_rooms = read_int("Enter new Number of Rooms: ")
                entity.num_rooms = num_rooms
            elif isinstance(entity, ParkingSpace):
                location = input("Enter new Location: ")
                entity.location = location
            elif isinstance(entity, FoodCourt):
                theme = input("Enter new Food Court Theme: ")
                entity.theme = theme
            elif isinstance(entity, Booth):
                booth_type = input("Enter new Booth Type: ")
                entity.booth_type = booth_type
            print("Record updated successfully!")
            return
    print("Record not found.")

def delete_record(entities):
    delete_id = input("Enter entity ID to delete: ")
    for i, entity in enumerate(entities):
        if entity.entity_id == delete_id:
            del entities[i]
            print("Record deleted successfully!")
            return
    print("Record not found.")

def sort_records(entities):
    entities.sort(key=lambda x: x.name)
    print("Records sorted by name.")

def main():
    entities = []

    while True:
        print("\nMenu:")
        print("1. Add Record")
        print("2. Display All Records")
        print("3. Search Record by ID")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Sort Records")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_record(entities)
        elif choice == '2':
            display_all_records(entities)
        elif choice == '3':
            search_record_by_id(entities)
        elif choice == '4':
            update_record(entities)
        elif choice == '5':
            delete_record(entities)
        elif choice == '6':
            sort_records(entities)
        elif choice == '7':
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
