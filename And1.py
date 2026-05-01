# Three No Campare
a=int(input("enter first number = "))
b=int(input("enter Second number = "))
c=int(input("enter third number = "))
d=int(input("enter fouth number = "))
e=int(input("enter fivth number "))

if(a>b)and(a>c)and(a>d)and(a>e):
    print("a is greater than b,c,d and e")

elif(b>a)and(b>c)and(b>d)and(b>e):
    print("b is greater than a,c,d and e")

elif(c>a)and(c>b)and(c>d)and(c>e):
    print("c is greater than b,a,d and e")

elif(d>b)and(d>c)and(d>a)and(d>e):
    print("d is greater than b,c,a and e")

else:
     print("e is greater than b,c,a and d")
