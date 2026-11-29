# Command-Line Arguments

# To pass values ​​directly when running a program from the terminal, the `argv` list from the `sys` module is used:

# File name: cli_demo.py
import sys

print("Script Name:", sys.argv[0])
print("All Arguments:", sys.argv[1:])

if len(sys.argv) >= 3:
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    print("Sum:", a + b)