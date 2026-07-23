'''a=lambda x:x**2
print(a(5))'''

'''
a=[1,10,30,9,60,20,25]
b=list(filter(lambda x:x%2==0,a)) #if we use !==0 odd num will be prited
print(b)'''



a=[1,10,30,9,60,20,25]
b=list(filter(lambda x:x%2==0,a)) #if we use !==0 odd num will be prited
c=list(map(lambda x:x**2,a))# power of 2 of all the elements in the list
print(b)
print(c)



