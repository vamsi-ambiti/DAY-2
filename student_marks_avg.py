def students():
    maths=int(input("enter marks:"))
    telugu=int(input("enter marks:"))
    english=int(input("enter marks:"))
    total=maths+telugu+english
    print("total marks:",total)
    avg=total//3
    print("avg marks:",f"{avg:.2f}")

    if avg >= 90:
        print("Grade A")
    elif avg >= 75:
        print("Grade B")
    elif avg >45:
        print("Grade C")
    else:
        print("FAIL")
students()