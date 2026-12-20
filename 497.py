text = input()
substring = input()
positions = []
position = text.find(substring)
while position != -1:
    positions.append(position)
    position = text.find(substring, position + 1)
if positions:
    print(*positions)
else:
    print(-1)
