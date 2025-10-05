year = 0
month = 0
day = 0

month = int(input("Enter the month (1-12): "))
day = int(input("Enter the day (1-31): "))
year = int(input("Enter the year: "))

if 1 <= month <= 12:
    if 1 <= day <= 31:
        print(f"{month}/{day}/{year} is a valid date")
    else:
        print(f"{month}/{day}/{year} is an invalid date")
else:
    print(f"{month}/{day}/{year} is an invalid date")
