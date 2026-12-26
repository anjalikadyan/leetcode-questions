class Solution:
    def fe(self,n,dp):
        if n<=1:
            return n
        if (dp[n]!=-1):
            ans=dp[n]
        else:
            ans=self.fe(n-1,dp) + self.fe(n-2,dp)
            dp[n]=ans
        return ans
    def fib(self, n: int) -> int:
        dp=[-1]*(n+1)
        return self.fe(n,dp)