# program 4:count even and odd numbers

numbers = [10,13,50,43,50]

even = 0
odd = 0

for num in numbers:
    if  num % 2==0:
        even = even+1
    else:
        odd = odd+1
        
print("Even numbers:", even)
print("odd numbers:", odd)            