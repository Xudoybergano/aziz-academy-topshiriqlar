matn = input().lower()
print(sum(matn.count(h) for h in "aeiou"))