# program3: find the largest number

numbers = [10,20,100,30,150]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print(largest)