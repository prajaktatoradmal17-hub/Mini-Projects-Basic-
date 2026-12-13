##Inputs:
#Total Flat rent
#Total Food Ordered
#Grocery/Extra things
#Electricity units spend
#Electricity charge per unit
#Total Electricity bill = Electricity_Units*Charger_per_Unit
#Persons living in flat

#Output:
#Total amount each have to pay

Rent = int(input("Enter your hostel/flat rent:"))
Food= int(input("Enter amount of Food orderd:"))
Extra_Expenses= int(input("Enter Extra Expenses needed this month:"))
electricity_spend = int(input("Enter Total Electricity units spend:"))
charger_per_unit = int(input("Enter the charger per unit:"))
Total_Electricity_Bill = electricity_spend*charger_per_unit

Persons = int(input("Enter the number of persons living in the Hostel/Flat:"))

output = (Rent+Food+Total_Electricity_Bill+Extra_Expenses)//Persons

print("Total amount each person will pay:",output)
