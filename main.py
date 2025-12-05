a = int(input("Enter"))
if a % 2 == 0:
    print("weird")
elif a % 2 ==0 and a in range (2,6):
    print("not weird")
elif a % 2 ==0 and a in range (6,21):
    print("weird")
elif a % 2 ==0 and a > 20:
    print("not weird")