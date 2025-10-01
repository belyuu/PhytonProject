print("Введите год")
Year= int(input("Введите год: "))
Check= Year%4
if Check== 0:
    print("год високосный")
else:
    print ("год не високосный.")