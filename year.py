year=int(input("Enter your year."))
if (year%400==0) or (year%4==0 and year%100!=0):
    print("Your year is a leap year.")
else:
    print("Your year is not a leap year.")