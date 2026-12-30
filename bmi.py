"""BMI calculator."""
# Write code below 💖

user_input_mass = float(input("What is your mass in lbs? "))

user_input_height = float(input("What is your height in inches? "))

bmi = (user_input_mass/user_input_height**2)*703

print(f"Your estimated bmi is {bmi}")

