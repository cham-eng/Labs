dig1 = int(input("Enter the first digit: "))
dig2 = int(input("Enter the second digit: "))
dig3 = int(input("Enter the third digit: "))
dig4 = int(input("Enter the fourth digit: "))

if (dig1 == 8 or dig1 == 9) and (dig2 == dig3) and (dig4 == 8 or dig4 == 9):
    print("This is a valid telemarketer number.")
else:
    print("This is not a valid telemarketer number.")
    
    