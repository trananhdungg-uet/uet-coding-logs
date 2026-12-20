ds = list(map(int, input().split()))
n = len(ds)
dp = [1]*n
t = [-1]*n
for i in range(len(ds)):
  for j in range(i):
    if ds[j]<=ds[i] and dp[j]+1>=dp[i]:
      dp[i]= dp[j]+1
      t[i] = j
v = 0
for i in range(len(ds)):
  if dp[i]>dp[v]:
    v = i
g = []
while v!=-1:
  g.append(ds[v])
  v = t[v]
print(*g[::-1])