num=25
a=int(input("guess the number:"))
if num==a:
    print("you win")
elif num>a:
    print("Too Low")
else:
    print("Too High")