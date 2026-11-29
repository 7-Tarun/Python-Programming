# Regular Expressions

import re

text = "Exam on 15-12-2026, Room 304, Code BCA75"

# 1. findall -> saare numbers list mein
print("Numbers:", re.findall(r"\d+", text))          # ['15', '12', '2026', '304', '75']

# 2. search vs match
m1 = re.match(r"\d+", text)                          # None (kyunki start 'Exam' se hai)
m2 = re.search(r"[A-Z]{3}\d{2}", text)               # Match object for 'BCA75'
if m2:
    print("Course Code:", m2.group())

# 3. sub -> digits ko '*' se mask karna
masked = re.sub(r"\d", "*", text)
print("Masked:", masked)