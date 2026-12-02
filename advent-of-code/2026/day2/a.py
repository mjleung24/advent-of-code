with open("input.txt", "r") as file:
    data = file.read()

search = [[6,1,2,3,4,5],[5,6,1,2,3,4],[4,5,6,1,2,3],[3,4,5,6,1,2],[2,3,4,5,6,1,],[1,2,3,4,5,6]]
index = {}
for i, char in enumerate('roygbv'):
    index[char] = i

ans = 0

for i in range(len(data)):
    if i == 0:
      prevIndex = index['r']  
    else:
        prevIndex = index[data[i-1]]
    currIndex = index[data[i]]
    ans += search[prevIndex][currIndex]

print(ans)