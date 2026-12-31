n = int(input())
valid = []
for _ in range(n):
    s = input()
    try:
        valid.append(int(s))
    except ValueError:
        pass
print(len(valid))
print(sum(valid))