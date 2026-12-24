def odd (num):
    Ans = 0
    for i in range (1,num + 1,2):
        print(i, end = " ")
result = int(input("Enter the number :"))
odd(result)