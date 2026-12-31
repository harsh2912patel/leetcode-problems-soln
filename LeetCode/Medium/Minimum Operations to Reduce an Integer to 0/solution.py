class Solution:
    def minOperations(self, n: int) -> int:
    
        ops = 0
        while n:
            if n & 1:                 # last bit is 1
                ops += 1
                if n & 3 == 3:        # ends with 11 -> add 1 (carry kills the run)
                    n += 1
                else:                 # ends with 01 -> subtract 1
                    n -= 1
            n >>= 1
        return ops
        