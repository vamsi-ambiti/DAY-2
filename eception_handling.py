try:
    num=int(input("Enter a number: "))
    result=100/num
    print(result)
except ZeroDivisionError:
    print(":error:cannot divide by zero")
except ValueError:
    print(":error:enter a valid number")

else:
    print("success:",result)
finally:
    print("exception completed")