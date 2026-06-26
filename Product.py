class Product:

    def __init__(self,pro_id,name,price,Quntity):
        self.pro_id = pro_id
        self.name = name
        self.price = price
        self.Quntity = Quntity
  
    def display(self):

        print(f"product ID: {self.pro_id}")
        print(f"Name: {self.name}")
        print(f"Price: ${self.price}")
        print(f"Quantity: {self.Quntity}")
        print("-" * 20)

        