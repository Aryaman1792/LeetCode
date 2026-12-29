class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while t>0 and x<100:
            if x<70:
                t-=fastRate
                if t>=0:
                    x+=1
                
            else:
                t-=slowRate
                if t>=0:
                    x+=1
        return x
        