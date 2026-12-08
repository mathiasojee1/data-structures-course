import random

class MobilePhone:
    def __init__(self, brand, model, price, battery):
        self.brand = brand
        self.model = model
        self.price = price
        self.battery = battery

    def display_phone(self):
        print(f"-------------------------\nbrand: {self.brand}\nmodel: {self.model}\nprice: {self.price}\nbattery %: {self.battery}\n")

    def charge(self):
        if self.battery > 100:
            print(f"-------------------------\nphone is already full. {self.battery}%")

        else:
            charge = random.randint(1, 10)
            self.battery = max(0, self.battery - charge)
            print(f"-------------------------\nCharged {charge}% battery. {self.battery}%")

    def use_phone(self):
        if self.battery < 0:
            print("-------------------------\nBattery is dead (0%)! Please charge.")

        else:
            drain = random.randint(1, 10)
            self.battery = max(0, self.battery - drain)
            print(f"-------------------------\nUsed {drain}% battery. {self.battery}%")

phone1 = MobilePhone("apple", 17, 1800, 100)
phone2 = MobilePhone("Sony", "Xperia10 VIII", 600, 20)
phone3 = MobilePhone("samsung", "galaxy F70", 1500, 50)

# phone 1
phone1.use_phone()
phone1.charge()
phone1.display_phone()
print("\n-----------------------------------------\n")

# phone 2
phone2.use_phone()
phone2.charge()
phone2.display_phone()
print("\n-----------------------------------------\n")

# phone 3
phone3.use_phone()
phone3.charge()
phone3.display_phone()
print("\n-----------------------------------------\n")