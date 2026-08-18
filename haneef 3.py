budget=int(input("what is the budget"))
if budget >=8500 or budget <10000:
    print("first class")
elif budget >=5500 or budget <8500 :
    print("business class ticket")
elif budget >= 2100 or budget <5500:
    print("premium economy economy")
elif budget >= 1350 or budget <2100:
    print("economy ticket")        
else:
    print("budget is not enough for any ticket opt for a payment plan")
    
phobia=input("what is your phobia")
height=input("what is your height (ft)")
if phobia == ("height or flying"):
    print("do not assign passenger a window seat")
elif  phobia == ("claustrophobia"):
    print("do not assign passenger a middle seat")
else:
    print("no special seating arrangements needed")
if height >= ("6ft"):
    print("assign passenger a seat with extra legroom") 

