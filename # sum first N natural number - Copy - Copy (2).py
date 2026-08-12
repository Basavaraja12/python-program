# sum of first N natural number.
n = int(input("Enter total natural number:"))
total = 0
for i in range(1,n+1):
    total = total + i
    print("The total sum is:",total)