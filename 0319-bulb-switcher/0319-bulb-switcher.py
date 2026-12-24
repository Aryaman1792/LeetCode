import math
class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n>=1:
            a=math.isqrt(n)
        else:
            return 0
        return a
        
        