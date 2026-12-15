# =====================================================================
# Python Basics — Variables and Operators
# Every script starts here: store values, then combine them.
# =====================================================================

print("--- 1. Creating variables ---")
# A variable is a name pointing at a value. No type declaration needed.
age = 20                # int
height = 5.8            # float
name = "Vipin"          # str
is_student = True       # bool
nothing = None          # NoneType -> "no value yet"

print(f"age={age} height={height} name={name!r} is_student={is_student} nothing={nothing}")

print("\n--- 2. Naming rules ---")
# Allowed: letters, digits, underscore. Cannot start with a digit.
# Case sensitive: total and Total are two different variables.
# snake_case for variables, UPPER_CASE for constants.
MAX_MARKS = 100
student_count = 42
print(f"MAX_MARKS={MAX_MARKS}, student_count={student_count}")

print("\n--- 3. Multiple assignment ---")
x, y = 10, 20           # assign several at once
print(f"x={x} y={y}")
x, y = y, x             # swap without a temp variable
print(f"after swap: x={x} y={y}")
a = b = c = 0           # all point to the same value
print(f"a={a} b={b} c={c}")

print("\n--- 4. Arithmetic operators ---")
p, q = 17, 5
print(f"add       {p} + {q}  = {p + q}")
print(f"subtract  {p} - {q}  = {p - q}")
print(f"multiply  {p} * {q}  = {p * q}")
print(f"divide    {p} / {q}  = {p / q}")      # always returns a float
print(f"floor div {p} // {q} = {p // q}")     # drops the decimal part
print(f"modulus   {p} % {q}  = {p % q}")      # remainder
print(f"power     {p} ** {q} = {p ** q}")     # 17 to the power 5

print("\n--- 5. Comparison operators ---")
# Comparisons always produce a bool.
print(f"{p} >  {q}  -> {p > q}")
print(f"{p} <  {q}  -> {p < q}")
print(f"{p} >= {q}  -> {p >= q}")
print(f"{p} == {q}  -> {p == q}")
print(f"{p} != {q}  -> {p != q}")

print("\n--- 6. Logical operators ---")
# and -> both must be True | or -> at least one True | not -> flips the value
print("and:", p > 10 and q < 10)
print("or: ", p > 100 or q < 10)
print("not:", not is_student)
print("chained:", 0 < p < 100)   # same as p > 0 and p < 100

print("\n--- 7. Augmented assignment ---")
total = 0
total += 5      # total = total + 5

total *= 2      # total = total * 2

total -= 1      # total = total - 1

print("total:", total)

print("\n--- 8. Operator precedence ---")
# ** first, then * / // %, then + -, then comparisons, then not, and, or.
print("2 + 3 * 4      =", 2 + 3 * 4)        # 14, multiplication first
print("(2 + 3) * 4    =", (2 + 3) * 4)      # 20, brackets win
print("2 ** 3 ** 2    =", 2 ** 3 ** 2)      # 512, right to left
print("True or False and False =", True or False and False)  # and binds tighter

print("\n--- 9. Type conversion ---")
print(int("42"))         # text -> int
print(float("3.5"))      # text -> float
print(str(2026))         # number -> text
print(bool(0), bool(""), bool("hi"))   # 0 and "" are falsy
print(int(3.99))         # cuts decimals, does not round

# A failed conversion raises an error, so check the input first.
text = "abc"
if text.isdigit():
    print("converted:", int(text))
else:
    print(f"{text!r} is not a number, skipping conversion")

print("\n--- 10. Checking a type ---")
for value in [42, 3.14, "text", True, None]:
    print(f"{str(value):<8} -> {type(value).__name__}")
print("isinstance check:", isinstance(age, int))

print("\nVariables and operators complete.")
