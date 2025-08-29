# Base class: Home
class Home:
    def __init__(self, color, rooms):
        self.color = color
        self.rooms = rooms
        self._storage_items = []  # Encapsulation (protected)

    def add_to_storage(self, item):
        self._storage_items.append(item)
        print(f"{item} has been added to storage.")

    def show_storage(self):
        print("Storage contains:", self._storage_items)

    def describe(self):
        print(f"This home is {self.color} and has {self.rooms} rooms.")

    def move(self):
        print("The house is being moved by a truck 🚛")


# Subclass: SmartHome
class SmartHome(Home):
    def __init__(self, color, rooms, devices):
        super().__init__(color, rooms)
        self.devices = devices

    def describe(self):
        print(f"This smart home has {self.rooms} rooms and smart devices:")
        for device in self.devices:
            print(f"- {device}")

    def move(self):
        print("The smart home activates self-moving mode 🤖🏠")


# Subclass: MobileHome
class MobileHome(Home):
    def move(self):
        print("The mobile home drives itself to a new location 🚐🏠")


# ----------------------------
# 👇 Code to create and test objects
# ----------------------------

# Create a regular home
home1 = Home("Blue", 3)
home1.add_to_storage("Chairs")
home1.show_storage()
home1.describe()
print()

# Create a smart home
home2 = SmartHome("White", 4, ["Thermostat", "Security Camera", "Smart Lights"])
home2.add_to_storage("Laptop")
home2.show_storage()
home2.describe()
print()

# Create a mobile home
home3 = MobileHome("Yellow", 2)
home3.add_to_storage("Camping Gear")
home3.show_storage()
home3.describe()
print()

# ---------------------------------------
# 👇 Polymorphism: all homes "move" differently
# ---------------------------------------
print("POLYMORPHISM DEMO — move() method:\n")

homes = [home1, home2, home3]

for h in homes:
    print(f"{type(h).__name__} moving:")
    h.move()
    print()






    