# program 7: Find the smallest number in [45, 12, 78, 5, 30]

numbers = [45, 12, 78, 5, 30]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest number =", smallest)