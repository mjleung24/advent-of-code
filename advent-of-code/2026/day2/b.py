with open("input.txt", "r") as file:
    data = file.read()

search = [[6,1,2,3,4,5],[5,6,1,2,3,4],[4,5,6,1,2,3],[3,4,5,6,1,2],[2,3,4,5,6,1,],[1,2,3,4,5,6]]
index = {}
for i, char in enumerate('roygbv'):
    index[char] = i

score = {'r': 0, 'v': 1, 'b': 2, 'g':3, 'y': 4, 'o': 5, 'o': 6}
sorted_data = ''.join(sorted(data, key=lambda char: score.get(char)))

ans = 0
for i in range(len(sorted_data)):
    if i == 0:
      prevIndex = index['r']  
    else:
        prevIndex = index[sorted_data[i-1]]
    currIndex = index[sorted_data[i]]
    ans += search[prevIndex][currIndex]

print(ans)