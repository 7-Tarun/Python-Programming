# Append Content
with open("sample.txt", "a") as f:      #use "w" to overwrite the content
    f.write("\nNow the file has more Content!")

with open("sample.txt") as f:
    print(f.read())