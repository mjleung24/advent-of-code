from collections import defaultdict
data = []
with open("input.txt", "r") as file:
    for line in file:
        data.append(int(line.strip()))

counter = defaultdict(int)
first, firstCounter = None, 100
second, secondCounter = None, 100
third, thirdCounter = None, 100

for i in data:
    counter[i] += 1
ans = []
for key, value in counter.items():
    ans.append((key, value))
ans.sort(key=lambda x: x[1], reverse=False)

print(ans[0][0] * ans[1][0] * ans[2][0])