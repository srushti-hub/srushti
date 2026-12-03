# program 8:Count how many numbers are greater than 20 in [10, 25, 30, 15, 40].

numbers= [10, 25, 30, 15, 40]

count = 0

for num in numbers:
    if num > 20:
        count = count + 1
print("count =",count)        