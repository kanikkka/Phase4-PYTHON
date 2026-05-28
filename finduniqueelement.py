num=int(input("enter the number of eleemnts"))
arr=[]
unique={}
for i in range(num):
    element=int(input("enter the number"))
    arr.append(element)
    if element in unique:
        unique[element]+=1
    else:
        unique[element]=1
print("unique are")
for key, value in unique.items():
    if value==1:
        print(key)
