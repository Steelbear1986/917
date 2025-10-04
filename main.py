letters = [c for c in s if c.isalpha()]
letters.reverse()
result = ""
for c in s:
    if c.isalpha():
        result += letters.pop(0)
    else:
        result += c
return result