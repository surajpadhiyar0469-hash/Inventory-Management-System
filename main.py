import inventory as inv 
while True:
    print("<-----Inventory Management Menu----->")
    print("1.Add Products")
    print("2.View Products")
    print("3.Serach Products")
    print("4.Update Products")
    print("5.Delete Products")
    print("6.Manage Stocks")
    print("7.Generate Bill")
    print("8.Exit")
    try:
        choice=int(input("Enter Choice:"))
    except ValueError as err:
        print(f"Error Occurs As {err}")
    if choice==1:
        inv.add_product()

    elif choice==2:
        inv.view_product()

    elif choice==3:
        inv.search_product()

    elif choice==4:
        inv.update_product()

    elif choice==5:
        inv.delete_product()

    elif choice==6:
        inv.manage_stock()

    elif choice==7:
        inv.generate_bill()

    elif choice==8:
        print("Thank You")
        break

    else:
        print("Please Enter Valid Choice")


