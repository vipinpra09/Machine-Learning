# =====================================================================
# Python Basics — Comprehensions and Iterators
# A comprehension builds a list/set/dict in one readable line.
# =====================================================================

print("--- 1. The loop way vs the comprehension way ---")
squares_loop = []
for n in range(1, 6):
    squares_loop.append(n * n)

squares_comp = [n * n for n in range(1, 6)]

print("loop         :", squares_loop)
print("comprehension:", squares_comp)
print("same result  :", squares_loop == squares_comp)

print("\n--- 2. With a condition (filter) ---")
print("evens 0-10   :", [n for n in range(11) if n % 2 == 0])
print("odds 0-10    :", [n for n in range(11) if n % 2 == 1])

words = ["apple", "fig", "banana", "kiwi", "cherry"]
print("short words  :", [w for w in words if len(w) <= 4])

print("\n--- 3. Transform each item ---")
print("upper        :", [w.upper() for w in words])
print("lengths      :", [len(w) for w in words])
print("first letters:", [w[0] for w in words])

print("\n--- 4. if / else inside a comprehension ---")
# The condition before 'for' is a value choice, not a filter.
print("even/odd tag :", ["even" if n % 2 == 0 else "odd" for n in range(6)])

print("\n--- 5. Nested loops in a comprehension ---")
matrix = [[1, 2, 3], [4, 5, 6]]
print("flattened    :", [n for row in matrix for n in row])
print("pairs        :", [(a, b) for a in range(2) for b in range(2)])

print("\n--- 6. Set and dict comprehensions ---")
print("unique lengths :", {len(w) for w in words})
print("word -> length :", {w: len(w) for w in words})
marks = {"maths": 88, "physics": 76, "chemistry": 91}
print("passed only    :", {k: v for k, v in marks.items() if v >= 80})

print("\n--- 7. Generator expression ---")
# Same syntax as a list comprehension but with round brackets:
# values are produced one at a time and are not stored in memory.
gen = (n * n for n in range(1, 6))
print("type         :", type(gen).__name__)
print("first value  :", next(gen))
print("rest as list :", list(gen))
print("sum of squares 1-100:", sum(n * n for n in range(1, 101)))

print("\n--- 8. map and filter ---")
numbers = [1, 2, 3, 4, 5]
print("map square   :", list(map(lambda n: n * n, numbers)))
print("filter even  :", list(filter(lambda n: n % 2 == 0, numbers)))

print("\n--- 9. zip, reversed, sorted together ---")
names = ["Vipin", "Aman", "Riya"]
scores = [88, 76, 91]
paired = list(zip(names, scores))
print("paired       :", paired)
print("by score desc:", sorted(paired, key=lambda p: p[1], reverse=True))
print("names only   :", [p[0] for p in paired])

print("\n--- 10. When not to use a comprehension ---")
# Keep it readable: a comprehension that needs two levels of logic
# is usually clearer as a normal loop.
def classify(score):
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    return "C"

print("grades       :", [classify(s) for s in scores])

print("\nComprehensions complete.")
