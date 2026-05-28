num=int(input("enter the number of elment"))
frequentchar={}
for i in range(num):
    element=input("enter the charater")
    if element in frequentchar:
        frequentchar[element]+=1
    else:
        frequentchar[element]=1
        maxfreq=0
        mostfrrequentchar=""
        for chat,freq in 

