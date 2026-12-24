def Even(num):
    Ans = 0
    for i in range (2,num +1,2):
        print(i, end = " ")
result = int(input("Enter a number : "))
Even(result)