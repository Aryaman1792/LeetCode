class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set(nums)

        for i in nums:
            r=int(str(i)[::-1])
            if r not in s:
                return i
        return -1
        