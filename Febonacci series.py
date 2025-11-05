number=int(input("Enter number of terms: "))
a,b=0,1
for _ in range(number):
    print(a)
    a,b=b,a+b