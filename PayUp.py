restaurant_name=input("Which restaurant did you go to? --> ")
cost= float(input("How much did you spend on the dinner?(Enter in number) --> "))
service_charge_percent=float(input("How much was the service charge?(Enter the % in number e.g. 20 for 20%) --> ").strip("%"))
group_size=int(input("How many people were there?(Enter in number) --> "))
service_charge= (service_charge_percent*cost)/100
grand_total = cost + service_charge
per_person_pay = grand_total/group_size

print("Welcome to PayUp!")
print()
print(f"Here's the breakdown for the dinner at {restaurant_name}:")
print()
print(f"Cost: ${cost:.2f}")
print(f"Service charges: ${service_charge:.2f}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total:.2f}")
print()
print(f"Each person must PayUp: ${per_person_pay:.2f}")

