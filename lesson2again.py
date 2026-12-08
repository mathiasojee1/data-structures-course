class Restaurant:
    def __init__(self, rest_name, location, rating):
        self.rest_name = rest_name
        self.location = location
        self.rating = rating

    def display_restaurant(self):
        print(f"----------------------------\nRESTUARANT {self.rest_name}----------------------------\nlocation: {self.location}\nrating: {self.rating}")

class FoodOrder(Restaurant):
    def __init__(self, rest_name, location, rating, food, quantity, price_per):
        super().__init__(rest_name, location, rating)
        self.food = food
        self.quantity = quantity
        self.price_per = price_per

    def calculate_bill(self):
        pay = self.quantity * self.price_per
        return pay

    def display_order(self):
        print(f"----------------------------\nORDER\n----------------------------\nfood: {self.food}\nquantity: {self.quantity}\nprice per item: {self.price_per}\n---BILL---\n{self.calculate_bill()}")

customer1 = FoodOrder("pizza hut", "Italy", 5.0, "pizza magarita", 3, 13)
customer2 = FoodOrder("pizza hut", "Italy", 5.0, "pizza pepperoni", 6, 15)
customer3 = FoodOrder("pizza hut", "Italy", 5.0, "pizza pineapple", 5, 17)

# restaurant
customer1.display_restaurant()

# customer 1
customer1.display_order()

# customer 2
customer2.display_order()

# customer 3
customer3.display_order()


