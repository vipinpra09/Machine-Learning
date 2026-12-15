# =====================================================================
# Python Basics — Lists
# A list is an ordered, changeable collection that can hold mixed types.
# =====================================================================

print("--- 1. Creating lists ---")
fruits = ["apple", "banana", "cherry"]
mixed = [1, "two", 3.0, True, None]
empty = []
from_range = list(range(1, 6))
print(fruits)
print(mixed)
print("empty:", empty, "| from range:", from_range)

print("\n--- 2. Indexing and slicing ---")
print("first     :", fruits[0])
print("last      :", fruits[-1])
print("slice 0:2 :", fruits[0:2])
print("reverse   :", fruits[::-1])
print("length    :", len(fruits))

print("\n--- 3. Adding items ---")
fruits.append("date")             # add to the end
print("after append  :", fruits)
fruits.insert(1, "avocado")       # insert at an index
print("after insert  :", fruits)
fruits.extend(["fig", "grape"])   # add several items
print("after extend  :", fruits)

print("\n--- 4. Removing items ---")
fruits.remove("banana")           # remove by value
print("after remove      :", fruits)
last = fruits.pop()               # remove and return the last item
print("popped            :", last)
first = fruits.pop(0)             # remove and return by index
print("popped index 0    :", first)
del fruits[0]                     # delete by index, no return value
print("after del         :", fruits)
fruits.clear()
print("after clear       :", fruits)

print("\n--- 5. Updating and searching ---")
numbers = [10, 20, 30, 40]
numbers[1] = 25                   # replace an item
print("updated:", numbers)
if 30 in numbers:
    print("30 found at index", numbers.index(30))
print("count of 10:", numbers.count(10))

print("\n--- 6. Sorting ---")
scores = [88, 45, 92, 67]
print("original      :", scores)
print("sorted() copy :", sorted(scores))           # returns a new list
print("sorted desc   :", sorted(scores, reverse=True))
scores.sort()                                      # changes the list in place
print("sorted in place:", scores)
scores.reverse()
print("reversed       :", scores)

# Sort with a rule: by the second character of each word.
words = ["fig", "apple", "kiwi"]
print("by length:", sorted(words, key=len))

print("\n--- 7. Useful built-ins ---")
values = [4, 8, 1, 9]
print("sum  :", sum(values))
print("min  :", min(values))
print("max  :", max(values))
print("any >8:", any(v > 8 for v in values))
print("all >0:", all(v > 0 for v in values))

print("\n--- 8. Looping over a list ---")
for fruit in ["mango", "pear"]:
    print("item:", fruit)
for index, fruit in enumerate(["mango", "pear"], start=1):
    print(f"{index}. {fruit}")

print("\n--- 9. List comprehensions ---")
print("squares 1-5 :", [n * n for n in range(1, 6)])
print("evens 0-9   :", [n for n in range(10) if n % 2 == 0])
print("upper fruit :", [w.upper() for w in ["a", "b", "c"]])

print("\n--- 10. Nested lists ---")
matrix = [[1, 2, 3], [4, 5, 6]]
print("matrix      :", matrix)
print("row 0       :", matrix[0])
print("cell [1][2] :", matrix[1][2])
print("flattened   :", [n for row in matrix for n in row])

print("\n--- 11. Copying a list ---")
original = [1, 2, 3]
alias = original            # same object: both names change
alias.append(4)
print("after alias append, original:", original)
copy = original.copy()      # separate object
copy.append(5)
print("after copy append, original :", original)
print("the copy                    :", copy)

print("\nLists complete.")
