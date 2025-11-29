# You are climbing a staircase. It takes n steps to reach the top.
# Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

# Example 1:
# Input: n = 2
# Output: 2
# Explanation: There are two ways to climb to the top.
# 1. 1 step + 1 step
# 2. 2 steps


# Example 2:
#Input: n = 3
#Output: 3
#Explanation: There are three ways to climb to the top.
# 1. 1 step + 1 step + 1 step
# 2. 1 step + 2 steps
# 3. 2 steps + 1 step

# Approach:
# start pointer will run from Ground 0 th position and when start reach top of the stair(nth stair)
# then we reach the end and say we reach using 1 way .

class Solution:
    def solve(self,s,nthStair,dp):
        if s==nthStair:
            return 1
        if s>nthStair:
            return 0
        if s in dp:
            return dp[s]    
        dp[s]=self.solve(s+1,nthStair,dp)+self.solve(s+2,nthStair,dp)
        return dp[s]        

    def climbStairs(self, n):
        start=0
        dp={}  # dp dict to help memoization 
        ans=self.solve(start,n,dp)
        return ans


 