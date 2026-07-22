a=int(input("Enter a number:"))
if a<=100 :
    print("electricity bill is :",a*5)
if a>100  and a<=200 :
    print("electricity bill is :",100*5+(a-100)*7)
if a>200 :
    print("electricity bill is :",100*5+100*7+(a-200)*10)