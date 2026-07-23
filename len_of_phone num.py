def phone_number(num):   
    if len(num) == 10 and num.isdigit():
        print("Valid phone number")
    else:
        print("Invalid phone number")
num = input("Enter a phone number: ")
phone_number(num)