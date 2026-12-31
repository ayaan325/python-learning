#simple program to calculate the hypotenuse of a right triangle using the Pythagorean theorem.

a_value = float(input("Enter the length of side a: "))

b_value = float(input("Enter the length of side b: "))

hypotenuse_value = ((a_value**2)+(b_value**2))**0.5

print(f"The hypotenuse for this triangle is {hypotenuse_value: .2f}")
