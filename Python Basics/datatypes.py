# Integer
age = 25
# Float
pi = 3.14159
# String
name = "Alice"
# Boolean
is_active = True

print(f"Name: {name}, Age: {age}, Pi: {pi}, Active: {is_active}")
print(f"Types: {type(name)}, {type(age)}, {type(pi)}, {type(is_active)}")
print(f"Name:{name}")
print(type(name))
print(int(pi))

# =====================================================================
# Python Basics — the core syntax you use in every script
# =====================================================================

print("\n--- 1. Variables and assignment ---")
x = 10              # integer
y = 2.5             # float
greeting = "Hello"  # string
flag = False        # boolean
nothing = None      # NoneType (means "no value")

a, b = 1, 2         # multiple assignment
a, b = b, a         # swap without a temporary variable
print(f"x={x} y={y} greeting={greeting!r} flag={flag} nothing={nothing}")
print(f"after swap: a={a} b={b}")

# Naming rules: letters, digits, underscore; cannot start with a digit.
# Use snake_case for variables and constants in UPPER_CASE.
MAX_MARKS = 100

print("\n--- 2. Data types and type checking ---")
values = [42, 3.14, "text", True, None, [1, 2], (1, 2), {1, 2}, {"k": "v"}]
for value in values:
    print(f"{str(value):<12} -> {type(value).__name__}")

print("\n--- 3. Type conversion (casting) ---")
print(int("25"))        # string -> int
print(float("3.5"))     # string -> float
print(str(99))          # number -> string
print(int(3.99))        # float -> int  (cuts the decimals, no rounding)
print(bool(0), bool(""), bool("hi"))  # 0 and "" are False, any text is True
print(round(2.567, 2))  # rounding instead of cutting

# Invalid conversions raise an error, so guard them:
text = "abc"
if text.isdigit():
    print(int(text))
else:
    print(f"{text!r} is not a number, cannot convert")

print("\n--- 4. Operators ---")
p, q = 7, 2
print(f"add {p + q}, sub {p - q}, mul {p * q}, div {p / q}")
print(f"floor div {p // q}, modulus {p % q}, power {p ** q}")
print(f"comparisons: {p > q}, {p == q}, {p != q}, {p <= q}")
print(f"logic: {p > 5 and q < 5}, {p > 50 or q < 5}, {not flag}")
print(f"membership: {'ell' in greeting}, {3 in [1, 2, 3]}")
print("augmented:", end=" ")
total = 0
total += 5
total *= 2
print(total)

print("\n--- 5. Strings ---")
s = "Python Basics"
print(s.lower(), "|", s.upper(), "|", s.title())
print("length:", len(s))
print("first char:", s[0], "| last char:", s[-1])
print("slice 0:6 ->", s[0:6], "| slice -6: ->", s[-6:])
print("step slice [::2] ->", s[::2])
print("strip:", "  padded  ".strip())
print("replace:", s.replace("Basics", "Programming"))
print("split:", "a,b,c".split(","))
print("join:", "-".join(["a", "b", "c"]))
print("startswith Python:", s.startswith("Python"), "| in:", "Basic" in s)
print("f-string formatting: {:.2f} ->", f"{pi:.2f}")
print("aligned: |{:>8}|{:<8}|".format("right", "left"))

print("\n--- 6. Lists (ordered, changeable) ---")
fruits = ["apple", "banana", "cherry"]
fruits.append("date")
fruits.insert(1, "avocado")
fruits.remove("banana")
print("list:", fruits, "| length:", len(fruits))
print("index 0:", fruits[0], "| last:", fruits[-1])
print("slice 1:3:", fruits[1:3])
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")
print("sorted:", sorted(fruits), "| reversed:", list(reversed(fruits)))
print("sum of numbers:", sum([1, 2, 3, 4]), "| max:", max([1, 5, 3]))
squares = [n * n for n in range(1, 6)]        # list comprehension
evens = [n for n in range(10) if n % 2 == 0]
print("squares:", squares, "| evens:", evens)

print("\n--- 7. Tuples, sets, dictionaries ---")
point = (3, 4)                     # tuple: fixed, ordered
print("tuple:", point, "| unpack:", end=" ")
xx, yy = point
print(xx, yy)

unique = {1, 2, 2, 3}              # set: unique values, unordered
unique.add(4)
print("set:", unique, "| union:", unique | {5}, "| intersection:", unique & {2, 3})

student = {"name": "Alice", "age": 25, "course": "B.Tech"}   # dict: key -> value
student["city"] = "Ghaziabad"      # add
student["age"] = 26                # update
print("dict:", student)
print("keys:", list(student.keys()))
print("values:", list(student.values()))
print("get with default:", student.get("marks", "not set"))
for key, value in student.items():
    print(f"  {key}: {value}")

print("\n--- 8. Conditionals ---")
marks = 78
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "F"
print(f"marks {marks} -> grade {grade}")

# Ternary (one-line if)
status = "pass" if marks >= 40 else "fail"
print("status:", status)

# Combine conditions
if marks >= 40 and is_active:
    print("student is active and passed")

print("\n--- 9. Loops ---")
for i in range(1, 6):              # range(stop) / range(start, stop) / range(start, stop, step)
    print(f"range {i}", end=" ")
print()

count = 3
while count > 0:                   # repeats while the condition is True
    print(f"while {count}", end=" ")
    count -= 1
print()

for n in range(1, 11):
    if n == 6:
        break                      # stop the loop
    if n % 2 == 0:
        continue                   # skip this iteration
    print("odd:", n, end="  ")
print()

print("\n--- 10. Functions ---")
def greet(person, punctuation="!"):
    """Return a greeting string for the given person."""
    return f"Hello, {person}{punctuation}"

print(greet("Vipin"))
print(greet("Alice", "?"))

def add_all(*numbers):             # takes any number of arguments
    return sum(numbers)

print("add_all:", add_all(1, 2, 3, 4))

def describe(**details):           # takes named arguments as a dict
    return ", ".join(f"{k}={v}" for k, v in details.items())

print("describe:", describe(name="Vipin", course="CSE"))

square = lambda n: n * n           # small one-line function
print("lambda square:", square(7))

def is_even(n):
    return n % 2 == 0

print("even numbers 1-10:", [n for n in range(1, 11) if is_even(n)])

print("\n--- 11. Errors (try / except) ---")
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("this line always runs")

print("\n--- 12. Input (uncomment to run interactively) ---")
# name_input = input("Enter your name: ")
# age_input = int(input("Enter your age: "))     # input() always returns a string
# print(f"Hello {name_input}, next year you will be {age_input + 1}")

print("\nBasics complete.")
