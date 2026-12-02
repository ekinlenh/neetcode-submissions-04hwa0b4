class Solution:
    def climbStairs(self, n: int) -> int:
        # 1. Let S[k] be the number of ways to reach k from step 0
        # 2. S[0] = 1, S[1] = 1 (got here from step 0 only)
        # 3. To get to S[k], you got here from S[k-1] or S[k-2],
        #    so, S[k] = S[k-1] + S[k-2] b/c you want number of ways
        # 4. Order problems from 0 to n
        # 5. S[n]

        s = [0] * (n+1)
        s[0] = 1
        s[1] = 1

        for k in range(2, n + 1):
            s[k] = s[k-1] + s[k-2]

        return s[n]