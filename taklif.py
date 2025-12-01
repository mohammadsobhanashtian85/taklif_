#taklif
s=int(input("enter first number->"))
l=int(input("enter secend number->"))
for i in range(s,l+1):
    p=0
    for j in range(1,i+1):
        if i%j==0:
            p=p+1
    if p==2:
        print(i)            
