a=input("Enter a character: ")
count=0
for i in a:
    
    if i in 'aeiouAEIOU':
        count+=1
        
print("Total number of vowels:",count)