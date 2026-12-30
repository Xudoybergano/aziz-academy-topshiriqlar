import csv
n = int(input())
rows = [input() for _ in range(n)]
reader = list(csv.reader(rows))
data = reader[1:]
best = data[0]
for r in data[1:]:
    if int(r[1]) > int(best[1]):
        best = r
print(best[0] + " " + best[1])