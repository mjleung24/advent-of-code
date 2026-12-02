with open("input.txt", "r") as file:
    data = file.read().strip()

search = [[6,1,2,3,4,5], [5,6,1,2,3,4], [4,5,6,1,2,3,], [3,4,5,6,1,2], [2,3,4,5,6,1], [1,2,3,4,5,6]]
index = {}
for i, char in enumerate('roygbv'):
    index[char] = i

score = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}
data = ''.join(sorted(data, key=lambda char: score.get(char)))

ans = 0
for i in range(len(data)):
    if i == 0:
        prevIndex = index['r']
    else:
        prevIndex = index[data[i-1]]
    currIndex = index[data[i]]
    ans += search[prevIndex][currIndex]

print(ans)
