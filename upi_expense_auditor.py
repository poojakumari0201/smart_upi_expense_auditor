#-----1.User Inputs & Budget Setup-----
monthly_budget = abs(float(input("Enter Monthly Budget (INR):")))
rent_spend = abs(float(input("Enter Rent Expense (INR):")))
food_spend = abs(float(input("Enter Food Expense (INR):")))
travel_spend = abs(float(input("Enter Travel Expense (INR):")))
num_people = int(input("Enter Number of people to Split With:"))

#------2.Total,Budget status & Category Alerts-------
total_spend = rent_spend + food_spend + travel_spend
remaining_budget = monthly_budget - total_spend

is_over_budget= total_spend >= monthly_budget
is_high_food_spend = food_spend > 5000
is_high_travel_spend = travel_spend > 3000
need_attention = is_over_budget or is_high_food_spend or is_high_travel_spend

#------3.Split Calculation (Handles Zero People Safely)--------
if num_people > 0 :
    exact_share = total_spend/num_people
    whole_rupees = total_spend//num_people
    paise_remainder = total_spend % num_people
else:
    exact_share = 0.0
    whole_rupees = 0.0
    paise_remainder = 0.0
#-----4.Summary Report--------
print("\n-----Expense & Split Summary-----")
print("Monthly Budget:",monthly_budget)
print("Rent Expense:",rent_spend)
print("Food Expense:",food_spend)
print("Travel Expense:",travel_spend)
print("Total Expense:",total_spend)
print("Remaining Budget:",remaining_budget)
print("Over Budget:",is_over_budget)
print("High Food Spend Alert:",is_high_food_spend)
print("High Travel Spend Alert:",is_high_travel_spend)
print("Smart Alert Triggered:",need_attention)
if num_people > 0 :
    print("Exact Share Per Person:",round(exact_share, 2))
    print("Whole Rupees Per person:",whole_rupees)
    print("Remaining Amount:",paise_remainder)
else:
    print("Split skipped: Number of people must be greater than 0.")
    
