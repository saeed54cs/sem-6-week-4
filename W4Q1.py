def average_of_marks(marks_list):
    return sum(marks_list) / 5

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def rectangle_perimeter(length, width):
    return 2 * (length + width)

new = []
for i in range(0,3):
    new.append(int(input(f"ENTER VALUE {i+1} : ")))

print("Average =", average_of_marks(new))


n=int(input("Enter Temperature in °C : "))
fahrenheit = celsius_to_fahrenheit(n)
print("Temperature in Fahrenheit = ", fahrenheit, "°F")

l= int(input("Enter length : "))
w= int(input("Enter width : "))
perimeter = rectangle_perimeter(l, w)
print("Perimeter of the Rectangle =", perimeter)

