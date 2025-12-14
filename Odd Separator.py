nums = [1,2,3,4,5,6,7,8,9]
evens = []
odds = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
    else:
        odds.append(n)
print("Evens:", evens)
print("Odds:", odds)
