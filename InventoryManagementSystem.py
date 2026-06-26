from Product import Product
class InventoryManagement:
    def __init__(self):
        self.products = []

    def addproduct(self):
        pro_id = int(input("Enter product ID: "))
        name = input("Enter product name: ")
        price = int(input("Enter the price: "))
        Quntity = int(input("Enter the quntity: "))
     
        product = Product(pro_id,name,price,Quntity)
        self.products.append(product)
        print("Product added successfully")

    def displayproduct(self):
        print("Displaying all products")

    def Searchproduct(self):
        print("Searching for product")

    def Updateproduct(self):
        print("Updating product quantity")

    def Deleteproduct(self):
        print("Deleting product")

            


    

