print("Enter strings (Enter 'done' to end entering strings): ")
lines = []
while True:
    line = input()
    if line.lower() == 'done':
        break
    lines.append(line)

print("Capitalize entered lines: ")
for line in lines:
    print(line.upper())