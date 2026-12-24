def summation(num):
    Ans = 0
    for i in range (1,num +1):
        Ans = Ans + i
    print ("summation is :",Ans)
result = int(input("Enter the number : "))
summation(result)