#simple program to convert fahrenheit to celsius

current_fahrenheit = float(input("Enter temperature in Fahrenheit: "))

celsius = (current_fahrenheit - 32)/1.8

print(f"The temperature in Celsius is {celsius: .0f}")