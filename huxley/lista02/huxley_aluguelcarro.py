d = int(input())
km = int(input())
total = ((d * 30) + (km * 0.01))
totald = (total - (total * 0.1))

print(f"{totald:.2f}")