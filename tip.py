x = float(input("How much was the meal? "))
y = float(input("What percentage would you like to tip? "))
y1 = y / 100
tip = x * y1
print(f"Leave ${tip : .2f}")
