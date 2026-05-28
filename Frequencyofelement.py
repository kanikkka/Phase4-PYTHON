num=int(input("enter the number"))
arr=[]
frequency={}
for i in range(num):
    element=int(input("enter the number"))
    arr.append(element)
    
    if i in frequency:
            frequency[i]+=1
    else:
            frequency[i]=1
            print(frequency)
            print(arr)
            
