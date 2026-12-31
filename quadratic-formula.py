#simple program to calculate the roots of a quadratic equation using the quadratic formula.

a_value = float(input("Enter 'a' value: "))

b_value = float(input("Enter 'b' value: "))

c_value = float(input("Enter 'c' value: "))

quadratic_formula_1 = (-b_value + (b_value**2 - 4 * a_value * c_value) ** 0.5) / ( 2 * a_value)


quadratic_formula_2 = (-b_value - (b_value**2 - 4 * a_value * c_value) ** 0.5) / (2 * a_value)


print(f"The first root is {quadratic_formula_1}")
print(f"The second root is {quadratic_formula_2}")

