def fun1(n):
    it =0
    it=it+1
    print("Number of iteration,",it)
    print (n*(n+1)/2)
n = int(input("Enter any number: "))
fun1(n)
def fun2(n):
    sum = 0
    it1 = 0
    for i in range(1,n+1):
        it1 = it1+1
        sum = sum+i
    print("Number of iteration,",it1)
    print (sum)
fun2(n)
def fun3(n):
    sum = 0
    it2 = 0
    for i in range(1, n+1):
        for j in range(1, i+1):
            it2 = it2+1
            sum = sum +1
    print("Number of iteration,",it2)
    print (sum)
fun3(n)