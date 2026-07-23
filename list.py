a=[1,1,2,3,4,5,5]
print(set(a))


marks={
    'vamsi':90,
    'charan':80,
    'nithin':70,
    'suresh':50
}
for name, value in marks.items():
    if value > 50:
        print(f"{name}: {value}")
