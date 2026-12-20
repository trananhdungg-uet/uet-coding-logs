ds = eval(input())
k = len(ds)
dp = [1]*k
for i in range(k):
  for j in range(i):
    if ds[j]<ds[i] and dp[j]+1>dp[i]:
      dp[i] = dp[j]+1
print(max(dp))
      
  