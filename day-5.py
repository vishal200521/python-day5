"""#CHECK EVEN OR ODD for all the numbers
n1,n2,n3=map(int,input().split())
if n1%2==0:
    print("n1 is even")
else:
    print("n1 is odd")
if(n2%2==0):
    print("n2 is even")
else:
    print("n3 is odd")
if(n3%2==0):
    print("n3 is even")
else:
    print("n3 is odd")"""

# USING LOOPS

"""# find which is even or odd from the numbers

lst=[11,12,13,14,15]
for ind in range(0,5,1):
    if lst[ind]%2==0:
        print(lst[ind],"even")
    else:
        print(lst[ind],"odd")"""

"""#print even numbers between 20to40

for ind in range(20,41,2):
    print(ind,"is even")
"""
"""#print even numbers between 20to40
for n in range(20,41):
    if n%2==0:
        print(n,"is even")
    else:
        print(n,"is odd")"""

"""# print 1 to 100
for n in range(0,101):
    print(n,end=" ")#by using space
    """

"""#find the sum of n natural numbers
n=int(input())
total=0
for n in range(1,n+1):
    total=total+n
    print(total,end=" ")""""
