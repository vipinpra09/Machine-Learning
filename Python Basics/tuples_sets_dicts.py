# =====================================================================
# Python Basics — Tuples, Sets and Dictionaries
# tuple -> fixed and ordered | set -> unique, unordered | dict -> key -> value
# =====================================================================

print("--- 1. Tuples: ordered and unchangeable ---")
point = (3, 4)
single_item = (5,)          # trailing comma makes it a tuple, not a number
empty_tuple = ()
print("point       :", point)
print("single item :", single_item, type(single_item).__name__)
print("empty       :", empty_tuple)
print("first / last:", point[0], point[-1])
print("length      :", len(point))

print("\n--- 2. Tuple unpacking ---")
x, y = point
print(f"unpacked -> x={x} y={y}")
first, *rest = (1, 2, 3, 4)     # star collects the remainder into a list
print("first:", first, "| rest:", rest)

# Tuples are immutable, so this would fail:
# point[0] = 99  -> TypeError

print("\n--- 3. Why tuples are useful ---")
# 1) fixed records  2) can be dictionary keys  3) safe to share
student = ("Vipin", "CSE", 2026)
name, branch, year = student
print(f"{name} | {branch} | {year}")
locations = {("Delhi", "India"): 110001}   # tuple as a dict key
print("lookup by tuple key:", locations[("Delhi", "India")])

print("\n--- 4. Sets: unique values only ---")
numbers = {1, 2, 2, 3, 3, 3}
print("duplicates removed:", numbers)
empty_set = set()           # {} creates an empty dict, not a set
print("empty set:", empty_set, "| type:", type(empty_set).__name__)
print("from list:", set([1, 1, 2, 3]))

print("\n--- 5. Set operations ---")
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("union        a | b :", a | b)
print("intersection a & b :", a & b)
print("difference   a - b :", a - b)
print("symmetric    a ^ b :", a ^ b)
print("subset a<=b        :", a <= b)

print("\n--- 6. Adding and removing set items ---")
s = {1, 2, 3}
s.add(4)
print("after add   :", s)
s.discard(99)               # no error if missing; remove() would raise
print("after discard:", s)
s.update([5, 6])
print("after update :", s)

print("\n--- 7. Dictionaries: key -> value ---")
student = {
    "name": "Vipin",
    "age": 20,
    "course": "B.Tech",
}
print("dict    :", student)
print("by key  :", student["name"])
print("get     :", student.get("city", "not set"))   # safe: no KeyError

print("\n--- 8. Changing a dictionary ---")
student["city"] = "Ghaziabad"    # add a new key
student["age"] = 21              # update an existing key
print("after add/update:", student)
removed = student.pop("city")    # remove and return the value
print("popped          :", removed)
del student["course"]            # delete a key
print("after del       :", student)
print("keys   :", list(student.keys()))
print("values :", list(student.values()))
print("items  :", list(student.items()))
print("'name' in dict:", "name" in student)

print("\n--- 9. Looping over a dictionary ---")
marks = {"maths": 88, "physics": 76, "chemistry": 91}
for subject, score in marks.items():
    print(f"  {subject:<10} {score}")
print("highest:", max(marks, key=lambda subject: marks[subject]))
print("average:", round(sum(marks.values()) / len(marks), 2))

print("\n--- 10. Dictionary comprehension ---")
squares = {n: n * n for n in range(1, 5)}
print("squares       :", squares)
passed = {k: v for k, v in marks.items() if v >= 80}
print("only >= 80    :", passed)

print("\n--- 11. Nested structures ---")
classroom = {
    "CS101": {"title": "Intro to Programming", "students": ["Vipin", "Aman"]},
    "CS102": {"title": "Data Structures", "students": []},
}
for code, info in classroom.items():
    print(f"{code} -> {info['title']} ({len(info['students'])} students)")

print("\nTuples, sets and dictionaries complete.")
