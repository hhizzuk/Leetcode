class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #c(n) = min coins to make amount n

        coin = [0] * (amount + 1)

        #base case
        coin[0] = 0

        '''
        for any amount n, with coins c1, c2, ... cK
        c(n) = 1 + min( C(n - ci))
        '''
        for i in range(1, amount + 1):
            #backtracking
            for c in coins:
                if i - c >= 0:
                    coin[i] = min(coin[i], 1 + coin[i - c])


        return coin[amount]

    def dfs_coinChange(self, coins: List[int], amount: int) -> int:
        def dfs(remaining):
            if remaining == 0:
                return 0
            if remaining < 0:
                return float('inf')
            
            best = float('inf')

            for coin in coins: 
                result = dfs(remaining - coin)
                best = min(best, 1 + result)
            return best
        
        result = dfs(amount)

        if result != float('inf'):
            return result
        else:
            return -1