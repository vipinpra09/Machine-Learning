# =====================================================================
# Python Basics — Conditionals
# if / elif / else decide which block of code runs.
# Python uses indentation (4 spaces) instead of braces.
# =====================================================================

print("--- 1. The simplest if ---")
marks = 78
if marks >= 40:
    print("passed")          # runs only when the condition is True

print("\n--- 2. if / else ---")
age = 16
if age >= 18:
    print("eligible to vote")
else:
    print("not eligible yet")

print("\n--- 3. if / elif / else chain ---")
# Checked top to bottom. The first True branch runs, the rest are skipped.
for marks in [95, 82, 67, 45, 20]:
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"
    print(f"marks {marks:>3} -> grade {grade}")

print("\n--- 4. Ternary (one-line if) ---")
marks = 78
status = "pass" if marks >= 40 else "fail"
print("status:", status)
print("label :", "high" if marks > 80 else "medium" if marks > 50 else "low")

print("\n--- 5. Combining conditions ---")
is_active = True
if marks >= 40 and is_active:
    print("active student who passed")
if marks < 40 or not is_active:
    print("needs attention")
else:
    print("nothing to flag")

print("\n--- 6. Truthiness ---")
# Empty/falsy values: 0, 0.0, "", [], (), {}, set(), None, False
for value in [0, 1, "", "text", [], [1], {}, None, False]:
    if value:
        print(f"{value!r:<8} -> truthy")
    else:
        print(f"{value!r:<8} -> falsy")

print("\n--- 7. Membership tests ---")
subjects = ["maths", "physics"]
print("'maths' in subjects  :", "maths" in subjects)
print("'art' not in subjects:", "art" not in subjects)

print("\n--- 8. Nested conditionals ---")
marks = 85
attendance = 80
if marks >= 40:
    if attendance >= 75:
        print("result: pass with attendance")
    else:
        print("result: detained for low attendance")
else:
    print("result: fail")

print("\n--- 9. match / case (Python 3.10+) ---")
def describe(day):
    match day.lower():
        case "saturday" | "sunday":
            return "weekend"
        case "monday":
            return "start of week"
        case _:
            return "weekday"

for day in ["Monday", "Saturday", "Wednesday"]:
    print(f"{day:<10} -> {describe(day)}")

print("\nConditionals complete.")
