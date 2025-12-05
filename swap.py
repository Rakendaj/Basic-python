n = input("enter a string")
for i in n:
    if i.isupper():
        print(i.lower(),end=' ')
    else:
        print(i.upper(),end=' ')
