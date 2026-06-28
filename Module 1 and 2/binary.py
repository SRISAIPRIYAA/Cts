a=list(map(int,input().split()))
x=int(input())
a.sort()
l=0
r=len(a)-1
while l<=r:
    m=(l+r)//2
    if a[m]==x:
        print("Element found at index",m)
        break
    elif a[m]<x:
        l=m+1
    else:
        r=m-1
else:
    print("Element not found")