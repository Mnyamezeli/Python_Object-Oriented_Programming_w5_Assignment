# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery=100):
        self.brand = brand
        self.model = model
        self.storage = storage  
        self.__battery = battery  


    def get_battery(self):
        return self.__battery

    
    def charge_battery(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.brand} {self.model} charged. Battery: {self.__battery}%")

    # Method to simulate making a call
    def make_call(self, number):
        if self.__battery <= 0:
            print(f"{self.brand} {self.model} cannot make a call. Battery dead!")
        else:
            self.__battery -= 5
            print(f"Calling {number} from {self.brand} {self.model}... Battery: {self.__battery}%")

    # Method to install apps
    def install_app(self, app_name):
        print(f"{app_name} installed on {self.brand} {self.model}.")


# Subclass (Inheritance & Polymorphism)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery=100, cooling_system=True):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Overriding method (Polymorphism)
    def install_app(self, app_name):
        if "Game" in app_name:
            print(f"High-performance optimization applied for {app_name} on {self.brand} {self.model}.")
        else:
            super().install_app(app_name)

    # unique method to Gaming Smartphone
    def enable_game_mode(self):
        print(f"Game mode enabled on {self.brand} {self.model}! Boosting CPU & GPU...")



phone1 = Smartphone("Samsung", "Galaxy S21", 128)
phone2 = GamingSmartphone("Asus", "ROG Phone 6", 256)

phone1.make_call("123-456-7890")
phone1.install_app("WhatsApp")

phone2.install_app("PUBG Mobile Game")
phone2.enable_game_mode()
phone2.charge_battery(20)
