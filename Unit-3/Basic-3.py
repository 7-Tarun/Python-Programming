# Reading a file & Pointer Control:
f = open("sample.txt")
print(f.readlines())
print(f.read())   # Empty cause f.readlines() already read the whole file and moved the cursor to the end.
f.seek(0)       # Moves the Pointer (cursor) back to the beginning
print(f.read())
f.close()     #Manual Close without with 

print("Is Closed: ",f.closed)