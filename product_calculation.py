product=input("Enter the product name: ")
price=int(input("enter price:"))
quantity=int(input("enter the quantity:"))
totalamount=quantity*price
print("total amount:",totalamount)
if totalamount>=5000:
    print("discount:",totalamount*10//100)
    print("final amount:",totalamount-totalamount*10//100)
else:
    print("no discount")

