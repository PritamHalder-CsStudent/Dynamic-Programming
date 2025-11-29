# You are given an integer array coins representing coins of different 
# denominations and an integer amount representing a total amount of money.

# Return the fewest number of coins that you need to make up that amount. 
# If that amount of money cannot be made up by any combination of the coins, return -1.

# Example 1:
'''
Input: coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 = 5 + 5 + 1
'''
# Example 2:
'''
Input: coins = [2], amount = 3
Output: -1
'''
# Example 3:
'''
Input: coins = [1], amount = 0
Output: 0
'''

class Solution:
    def solve(self,coins,amount,dp):
        if len(coins)==1 and amount%coins[0] !=0:  # test case 2
            return -1 
        if amount==0:   # test case 3
            return 0
        if amount<0:
            return float('inf')
        if amount in dp:
            return dp[amount]    
        ans=float('inf')        
        for c in coins:
            res=self.solve(coins,amount-c,dp)
            ans=min(ans,res+1)
        dp[amount]=ans    
        return ans            
    def coinChange(self, coins, amount):
        dp={}
        res=self.solve(coins,amount,dp)
        if res==float('inf'):
            return -1   # no combination possible, so we return -1 
        return res   

#  why  ans decleare as infinity -ans=float('inf')  ?
#  ans=infinity --> any real value (like 1,5,10,..) will be smaller, so update works correctly.
# if we started with ans=0, then 
#              min(0,something) would always stay 0
#              that's wrong, because minimum coins cannot be 0 unless amount=0  


# why add '1' with res -- ans=min(ans,res+1) ?
# when i pick a coin c, the recursion solves: min coins needed to make (amount-c)
# that result tell you the minimum coins needed after using coin c 
# but i also used om=ne coin right now (the coin c i just selected)
# so total coins= 1(current coin) + coins needed for (target-c) that's why i used res+1