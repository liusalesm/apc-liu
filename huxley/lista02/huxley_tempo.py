segundos = int(input())
h = (segundos // 3600)
r = (segundos % 3600)
m = (r // 60)
s = (r % 60)

print(f"{h} h {m} m {s} s")