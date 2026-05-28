num = int(input("Enter number of elements: "))

arr = []
frequency = {}

for i in range(num):
    element = int(input("Enter element: "))
    arr.append(element)

    if element in frequency:
        frequency[element] += 1
    else:
        frequency[element] = 1

print("Frequency Dictionary:", frequency)

print("Duplicate Elements:")

for key, value in frequency.items():
    if value > 1:
        print(key, "appears", value, "times")