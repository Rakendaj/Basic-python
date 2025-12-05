x = 567
r = 0
while x !=0:
    l = x%10
    r = x*10 + l
    x = x//10
    print(r)