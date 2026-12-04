file = open("sample.txt", "r")

lines = []

for line in file:
    lines.append(line)
    print(line)

file.close()
