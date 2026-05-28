num=int(input("enter th enumber of elements"))
arr=[]
for i in range(num):
    element=int(input("enter the number "))
    arr.append(element)
    target=int(input("enetr the element"))
    for i in range(num):
        for j in range(i+1,num):
            if arr[i]+arr[j]==target:
                print(arr[i],arr[j])