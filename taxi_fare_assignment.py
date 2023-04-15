#Taxi fares consist of a base fare of $4.00, plus $0.25 for every 140 meters travelled.
#This function that takes the distance in kilometers and returns the total fare as its result.

base_fare = 4.00 # $4.00 base fare
add_fare = 0.25 # $0.25 additional fare
user_input = float(input("Please enter the number of kilometers traveled: "))

def fare_calulator(kilometers): # function calculates the taxi fare based on the distance traveled (in kilometers)
    """
    Taxi fares consist of a base fare of $4.00, plus $0.25 for every 140 meters travelled.
    This function that takes the distance in kilometers and returns the total fare as its result.
    """
    print(f"${round((base_fare + (add_fare * (kilometers / 0.14))), 2)}") # rounds the fare to the nearest cent
                                            # 140 meters is equal to 0.14 kilometers
                                # adds $0.25 cents for every 0.14 kilometers travled
fare_calulator(user_input)