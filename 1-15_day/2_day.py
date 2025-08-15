print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))
bill_with_tip = bill * (1 + tip/100)
bill = bill_with_tip
split = bill/float(people) 
print("Each person should pay: ${:.2f}".format(split))

#len()
#print("oi"[-1])
#print(123_123_123) → printa 123123123
#print(type("hello"))
#round()
# score += 