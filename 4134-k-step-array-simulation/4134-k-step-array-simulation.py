class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        while k>0:
            updated =nums.copy()
            for i in range(len(nums)):
                a=False
                b=False
                if i==0:
                    a=False
                elif i!=0:
                    if nums[i]>nums[i-1]:
                        a=True
                if i==len(nums)-1:
                    b=False
                elif i!=len(nums)-1:
                    if nums[i]<=nums[i+1]:
                        b=True
                if a==True and b==False:
                    updated[i]+=1
                elif a==False and b==True:
                    updated[i]-=1
                # else:
                #     continue
            nums=updated
            k-=1
        return nums

        