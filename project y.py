print("Welcome to SmartAir Booking ✈️")
print("Let's find the best flight for you")

# Ask questions
name = input("What is your name? ")
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in cm: "))
phobia = input("Any phobia? type 'none', 'fear_of_flying', or 'claustrophobia': ")
budget = float(input("What is your budget in Naira? "))
experience = input("What experience do you want? 'luxury', 'comfort', or 'cheap': ")


user_data = {
    "name": name,
    "weight": weight,
    "height": height,
    "phobia": phobia,
    "budget": budget,
    "experience": experience
}

