# 6. Create a Car class with:
# 	brand
# 	model
# 	price
# Create three objects and display their information.

class A:
    def information(self, brand, model, price):
        self.brand=brand
        self.model= model
        self.price = price
    def display(self):
        print("the car brand is =", self.brand)
        print("The car model is =", self.model)
        print("The car price is =", self.price)

obj = A()
obj.information("BMW", "MG25", 12454334)
obj.display()

obj.information("AUTO", "MT500", 123456)
obj.display()