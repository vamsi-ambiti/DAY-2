def students():
    maths=int(input("enter marks:"))
    telugu=int(input("enter marks:"))
    english=int(input("enter marks:"))
    total=maths+telugu+english
    print("total marks:",total)
    avg=total//3
    print("avg marks:",f"{avg:.2f}")


    if avg>=40:
        print("PASS")
    else:
        print("FAIL")
students()