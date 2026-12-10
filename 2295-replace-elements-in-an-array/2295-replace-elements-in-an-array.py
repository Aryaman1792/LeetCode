class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos={}
        for i,j in enumerate(nums):
            pos[j]=i
        # return pos  
        for x,y in operations:
            idx=pos[x]
            nums[idx]=y
            # return nums
            pos[y]=idx
            # return pos
            del pos[x]
        return nums      