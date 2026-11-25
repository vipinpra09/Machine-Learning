# =====================================================================
# Python Basics — Functions
# A function is a named, reusable block of code: define once, call often.
# =====================================================================

print("--- 1. Defining and calling ---")
def greet():
    print("Hello from a function")

greet()
greet()

print("\n--- 2. Parameters and return values ---")
def add(a, b):
    """Return the sum of a and b."""
    return a + b

result = add(3, 4)
print("add(3, 4) =", result)

def square(n):
    return n * n

print("square(9) =", square(9))

print("\n--- 3. Default arguments ---")
def greet_person(name, punctuation="!"):
    return f"Hello, {name}{punctuation}"

print(greet_person("Vipin"))
print(greet_person("Aman", "?"))
print(greet_person("Riya", punctuation="."))     # keyword argument

print("\n--- 4. Positional vs keyword arguments ---")
def student(name, branch, year):
    return f"{name} | {branch} | {year}"

print(student("Vipin", "CSE", 2026))             # positional
print(student(year=2026, name="Vipin", branch="CSE"))  # keyword order is free

print("\n--- 5. *args and **kwargs ---")
def add_all(*numbers):                 # any number of positional args -> tuple
    return sum(numbers)

print("add_all(1,2,3,4) =", add_all(1, 2, 3, 4))

def describe(**details):               # named args -> dict
    return ", ".join(f"{k}={v}" for k, v in details.items())

print("describe:", describe(name="Vipin", course="CSE"))

def mixed(a, b=2, *args, **kwargs):
    return a, b, args, kwargs

print("mixed:", mixed(1, 3, 5, 7, flag=True))

print("\n--- 6. Returning several values ---")
def min_max(values):
    return min(values), max(values)    # returns a tuple

low, high = min_max([4, 8, 1, 9])
print(f"low={low} high={high}")

print("\n--- 7. Scope ---")
counter = 0                # global

def show():
    local_value = 10       # exists only inside this function
    print("inside:", local_value, "| sees global counter:", counter)

show()
# print(local_value)  would fail: name is not defined outside

def bump():
    global counter         # needed to rebind a global name
    counter += 1

bump()
bump()
print("global counter after bump:", counter)

print("\n--- 8. Docstrings ---")
def area_of_circle(radius):
    """Return the area of a circle for the given radius."""
    return 3.14159 * radius ** 2

print("area:", round(area_of_circle(5), 2))
print("docstring:", area_of_circle.__doc__)
help(area_of_circle)

print("\n--- 9. Lambda (short unnamed function) ---")
square_lambda = lambda n: n * n
print("lambda square(7):", square_lambda(7))
print("sorted by length:", sorted(["fig", "apple", "kiwi"], key=len))
print("sorted by score :", sorted([("a", 88), ("b", 92)], key=lambda item: item[1]))

print("\n--- 10. Functions as arguments ---")
def apply_twice(func, value):
    return func(func(value))

print("apply_twice(square, 3) =", apply_twice(square, 3))

print("\n--- 11. Recursion (a function calling itself) ---")
def factorial(n):
    if n <= 1:             # base case stops the recursion
        return 1
    return n * factorial(n - 1)

print("factorial(5) =", factorial(5))

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("fibonacci(10) =", fibonacci(10))

print("\n--- 12. Putting it together ---")
def average(values):
    """Return the average of a list, or 0.0 for an empty list."""
    if not values:
        return 0.0
    return sum(values) / len(values)

marks = [88, 76, 91, 65]
print(f"marks   : {marks}")
print(f"average : {average(marks):.2f}")
print(f"highest : {max(marks)} | lowest: {min(marks)}")

print("\nFunctions complete.")
