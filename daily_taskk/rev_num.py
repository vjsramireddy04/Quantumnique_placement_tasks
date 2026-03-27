n=int(input())
rev=0
while n>0:
    re=n % 10
    rev=rev*10+re
    n=n//10
print(rev)