a={1,2,2,1,3,4}
a.add(5)
print(a)

a={1,2,2,1,3,4}
a.remove(4)
print(a)

a={1,2,2,1,3,4}
a.discard(5)
print(a)


a={1,2,2,1,3,4}
a.pop()
print(a)


a={1,2,2,1,3,4}
b={1,2,3,4,5,6}
print(a|b)# union
print(a&b)# intersection
print(a-b)# difference
print(a^b)# symmetric difference