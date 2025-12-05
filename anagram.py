a = "CAT"
b = "ACT"

x=sorted(a.lower())
y=sorted(b.lower())
if x == y:
    print("ANAGRAM")
else:
    print("NOTANAGRAM")