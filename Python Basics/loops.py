# =====================================================================
# Python Basics — Loops
# for   -> repeat over a sequence (you know how many / what to walk)
# while -> repeat while a condition holds (stop when it goes False)
# =====================================================================

print("--- 1. for over a list ---")
for fruit in ["apple", "banana", "cherry"]:
    print("fruit:", fruit)

print("\n--- 2. for over a string ---")
for letter in "Python":
    print(letter, end=" ")
print()

print("\n--- 3. range() forms ---")
for i in range(5):            # 0,1,2,3,4
    print(i, end=" ")
print("<- range(5)")
for i in range(1, 6):         # 1..5
    print(i, end=" ")
print("<- range(1, 6)")
for i in range(0, 11, 2):     # start, stop, step
    print(i, end=" ")
print("<- range(0, 11, 2)")
for i in range(5, 0, -1):     # counting down
    print(i, end=" ")
print("<- range(5, 0, -1)")

print("\n--- 4. enumerate: index + value ---")
subjects = ["maths", "physics", "chemistry"]
for index, subject in enumerate(subjects, start=1):
    print(f"{index}. {subject}")

print("\n--- 5. zip: walk two lists together ---")
names = ["Vipin", "Aman", "Riya"]
scores = [88, 76, 91]
for name, score in zip(names, scores):
    print(f"{name:<6} {score}")

print("\n--- 6. while loop ---")
count = 3
while count > 0:
    print("countdown:", count)
    count -= 1                # forget this and the loop never ends
print("liftoff")

print("\n--- 7. break and continue ---")
for n in range(1, 11):
    if n == 6:
        break                 # exit the loop entirely
    if n % 2 == 0:
        continue              # skip the rest of this iteration
    print("odd:", n, end="  ")
print()

# while + break is common for reading input until a stop word.
queue = ["task1", "task2", "STOP", "task3"]
index = 0
while True:
    item = queue[index]
    if item == "STOP":
        print("stopping at index", index)
        break
    print("processing", item)
    index += 1

print("\n--- 8. else on a loop ---")
# The else block runs only when the loop finished without break.
for n in [2, 4, 6]:
    if n % 2 != 0:
        print("odd found")
        break
else:
    print("all numbers were even")

print("\n--- 9. Nested loops ---")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i * j}", end="  ")
    print()

print("\n--- 10. Loop patterns ---")
values = [4, 8, 15, 16, 23, 42]
total = 0
for v in values:
    total += v
print("sum built by hand:", total, "| built-in sum:", sum(values))

# Find the first match
for v in values:
    if v > 20:
        print("first value above 20:", v)
        break

# Count occurrences
count = 0
for v in values:
    if v % 2 == 0:
        count += 1
print("even values:", count)

print("\nLoops complete.")
