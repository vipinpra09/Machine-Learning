# =====================================================================
# Python Basics — Strings
# Text is immutable: methods return a new string, they never change
# the original.
# =====================================================================

print("--- 1. Creating strings ---")
single = 'hello'
double = "hello"
multi = """this string
spans several lines"""
print(single, "|", double)
print(multi)
print("length of 'hello':", len(single))

print("\n--- 2. Indexing and slicing ---")
s = "Python Basics"
print("first char  s[0]   :", s[0])
print("last char   s[-1]  :", s[-1])
print("slice       s[0:6] :", s[0:6])      # start 0, stop before 6
print("from 7      s[7:]  :", s[7:])
print("up to 6     s[:6]  :", s[:6])
print("last six    s[-6:] :", s[-6:])
print("every 2nd   s[::2] :", s[::2])
print("reversed    s[::-1]:", s[::-1])

print("\n--- 3. Changing case ---")
print(s.upper())
print(s.lower())
print(s.title())
print(s.swapcase())
print("capitalize:", "python".capitalize())

print("\n--- 4. Whitespace ---")
raw = "   padded text   "
print(f"original |{raw}|")
print(f"strip    |{raw.strip()}|")
print(f"lstrip   |{raw.lstrip()}|")
print(f"rstrip   |{raw.rstrip()}|")

print("\n--- 5. Searching inside a string ---")
text = "the quick brown fox jumps over the lazy dog"
print("find 'fox'    :", text.find("fox"))       # -1 when not found
print("index 'fox'   :", text.index("fox"))      # raises ValueError when missing
print("count 'the'   :", text.count("the"))
print("'fox' in text :", "fox" in text)
print("startswith    :", text.startswith("the"), "| endswith:", text.endswith("dog"))

print("\n--- 6. Split and join ---")
csv_line = "apple,banana,cherry"
parts = csv_line.split(",")
print("split   :", parts)
print("join    :", " - ".join(parts))
print("split on spaces:", text.split())          # no argument -> splits on whitespace
print("splitlines:", "line1\nline2\nline3".splitlines())

print("\n--- 7. Replace and trim ---")
sentence = "I like Java"
print(sentence.replace("Java", "Python"))
print("clean digits:", "abc123".strip("abc").strip("123"))
print("remove spaces:", "a b c".replace(" ", ""))

print("\n--- 8. f-strings (the modern way to format) ---")
name, marks, pi = "Vipin", 87, 3.14159
print(f"{name} scored {marks} marks")
print(f"two decimals: {pi:.2f}")
print(f"percentage : {marks / 100:.1%}")
print(f"padded     : |{marks:>6}|{marks:<6}|{marks:^6}|")
print(f"zero filled: {marks:05d}")
print(f"thousands  : {1234567:,}")
print(f"debug form : {name=} {marks=}")        # 3.8+: prints name and value

print("\n--- 9. Checking string content ---")
for value in ["123", "abc", "abc123", "   ", ""]:
    print(f"{value!r:<10} isdigit={value.isdigit():<5} isalpha={value.isalpha():<5} "
          f"isalnum={value.isalnum():<5} isspace={value.isspace()}")

print("\n--- 10. Strings are immutable ---")
word = "abc"
upper_word = word.upper()
print("original still:", word, "| new value:", upper_word)
# word[0] = "X"  would raise TypeError

print("\nStrings complete.")
