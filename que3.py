def Factorial():
    num = int(input("Enter a number : "))
    Ans = 1
    for i in range (1,num+1):
        Ans = Ans * i
    print("Factorial is : ",Ans)

Factorial()
