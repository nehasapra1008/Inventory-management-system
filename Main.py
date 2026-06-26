from InventoryManagementSystem import InventoryManagement

obj = InventoryManagement()

while True:
    print("\nInventory Management System")
    print("1.Add product")
    print("2.Display product")
    print("3.Search product")
    print("4.Update product quantity")
    print("5.Delete product")
    print("6.Exit")

    Choice = input("Enter your choice :")

    if Choice == "1":
        obj.addproduct()

    elif Choice == "2":
        obj.displayproduct()

    elif Choice == "3":
        obj.Searchproduct()

    elif Choice == "4":
        obj.Updateproduct()

    elif Choice == "5":
        obj.Deleteproduct()

    elif Choice == "6":
        print("Exit") 
        break
    else:
        ("Invalid choice")                  

     
    

    