class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # nums.sort()
        n=[]
        for i in nums:
            n.append(abs(i))
        n.sort()
        n[-3]=10**5
        return n[-2]*n[-1]*n[-3]

        