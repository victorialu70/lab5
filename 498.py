import re

encoded = input()
series = re.findall(r"(\d*)(\D)", encoded)
decoded = "".join(char * int(count or 1) for count, char in series)
print(decoded)
