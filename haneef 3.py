def ticket():
    budget=int(input("what is the budget"))
    if budget >=8500 and budget :
        print("first class")
    elif budget >= 5500 and budget < 8499:
        print("business class ticket")
    elif budget >= 2100 and budget < 5499:
        print("premium economy")
    elif budget >= 1350 and budget < 2099:
        print("economy ticket")        
    else:
        print("budget is not enough for any ticket opt for a payment plan")

    phobia=input("what is your phobia")
    height=input("what is your height (ft)")
    if phobia == "flying":
        print("do not assign passenger a window seat")
    elif  phobia == "claustrophobia":
        print("do not assign passenger a middle seat")
    else:
        print("no special seating arrangements needed")
    if height >= "6,0":
        print("assign passenger a seat with extra legroom") 
    else:
        print("no special seating arrangements needed")

ticket()

def show_payment_plan(price):
    print("\---Payment Plan---")
    print(f"1.pay in full: ${price:,}")
    print(f"2.pay in 3 months: ${price/3:,.2f} per month")
    print(f"3.pay in 6 months: ${price/6:,.2f} per month")

    choice=input("choose 1, 2, or 3:")return choice 
print("\nAvailable flights:")
for f in flights:
    print(f"{f['flight_id']}: {f['from']} to {f['to']}")

flight_choice=int(input(" pick flight number: "))
chosen_flight=flights[flight_choice-1]

print("\n---OUR RECOMMENDATION FOR YOU---")
print(f"hi {user['name']}, we suggest:")
print(f"class: {class_suggested}")
print(f"seat: {seat_suggested}")
print(f"price: ${price:,}")