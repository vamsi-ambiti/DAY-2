a=list(map(int, input().split()))
even_count=0
odd_count=0
print("count:",len(a))
for i in range(0,len(a)):
    if a[i]%2==0:
        even_count+= 1
    else:
        odd_count+= 1
print("Even count:", even_count)
print("Odd count:", odd_count)
