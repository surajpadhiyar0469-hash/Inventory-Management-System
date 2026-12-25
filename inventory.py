import json
products=[]
with open("products.json","r")as p:
    products=json.load(p)

def add_product():
    print("<-----Add product Details---->")
    id=id_validation()
    name=input("Enter Product Name:")
    price=float(input("Enter Product Price:"))
    quantity=int(input("Enter Product Quantity:"))

    d={
        "Id":id,
        "Name":name,
        "Price":price,
        "Quantity":quantity
    }

    products.append(d)

    with open("products.json","w") as p:
        json.dump(products,p,indent=4)

def view_product():
    print("<-----View Product----->")
    for product in products:
        print("Product Id:",product['Id']) 
        print("Product Name:",product['Name']) 
        print("Product Price:",product['Price'])
        print("Product Quantity:",product['Quantity'])
        print("----------------")

def search_product():
    print("<-----Search Product------>")
    found=0
    id=int(input("Enter Product Id:"))
    for product in products:
        if product["Id"]==id:
            print("Product Id:",product['Id']) 
            print("Product Name:",product['Name']) 
            print("Product Price:",product['Price'])
            print("Product Quantity:",product['Quantity'])
            print("----------------")
            found=1
    if found==0:
        print("-----Id Is Not Found-----")

def update_product():
    print("<-----Update Product------>")
    found=0
    id=int(input("Enter Product Id:"))
    for product in products:
        if product["Id"]==id:
            name=input("Enter Product Name:")
            price=float(input("Enter Product Price:"))
            quantity=int(input("Enter Product Quantity:"))
            product["Name"]=name
            product["Price"]=price
            product["Quantity"]=quantity
            found=1
    if found==0:
        print("-----Id Is Not Found-----")
    else:
        print("Product Upadted Successfully")
        with open("products.json","w") as p:
            json.dump(products,p,indent=4)

def delete_product():
    print("<-----Delete Product------>")
    found=0
    id=int(input("Enter Product Id:"))
    for product in products:
        if product["Id"]==id:
            products.remove(product)
            found=1
    if found==0:
        print("-----Id Is Not Found-----")
    else:
        print("Product Deleted Successfully")
        with open("products.json","w") as p:
            json.dump(products,p,indent=4)

def manage_stock():
    print("<-----Manage Stock------>")
    id=int(input("Enter Product Id:"))
    found=0
    for product in products:
        if product['Id']==id:
            found=1
            break
    if found==0:
        print("<-----Id Not Found----->")
        return

    while True:
        print("1.Add Stock")
        print("2.Reduce Stock")
        print("3.Exit")
        choice=int(input("Enter Choice:"))

        if choice==1:
            increase=int(input("Enter Quantity:"))
            if increase>0:
                print("Stock Increases Successfully")
                product['Quantity']+=increase
            else:
                print("Negative Value Is Not Allowed")

        elif choice==2:
            reduce=int(input("Enter Quantity:"))
            if reduce<=0:
                print("Enter Positive Quantity")
            elif reduce<=product['Quantity']:
                print("Stock Reduces Successfully")
                product['Quantity']-=reduce
            else:
                print("Insufficient Stock")
            
        
        elif choice==3:
            print("Thank You")
            break

        else:
            print("Please Enter Valid Choice")

    with open("products.json","w") as p:
        json.dump(products,p,indent=4)
    
def generate_bill():
    total_bill=0
    grand_total=0
    print("<-----Generate Bill------>")
    while True:
        id=int(input("Enter Product Id:"))
        found=0
        for product in products:
            if product['Id']==id:
                found=1
                break
        if found==0:
            print("<-----Id Not Found----->")
            continue
        
        quantity=int(input("Enter purchase Quantity:"))

        if quantity<=0:
            print("Enter Positive Quantity")

        elif quantity>product["Quantity"]:
            print("Insufficient Stock Of This Product")

        else:
            print("Name:",product["Name"])
            print("Price:",product["Price"])
            print("Quantity:",quantity)
            total_bill=product["Price"]*quantity
            product['Quantity']-=quantity
            print("Total Bill:",total_bill)
            grand_total+=total_bill

        choice=input("Do You Want To Purchace More (yes/no)?:")
        if choice!="yes":
            break

    print("Grand Total Bill:",grand_total)

    with open("products.json","w") as p:
        json.dump(products,p,indent=4)

    

def id_validation():
    id=int(input("Enter Product Id:"))
    for product in products:
        if product['Id']==id:
            print("Product Id Is Already Exists")
            return id_validation()
        
    return id