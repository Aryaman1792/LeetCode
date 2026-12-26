class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lst=[]
        bulbs.sort()
        for i in range(len(bulbs)):
            if bulbs[i] in lst:
                lst.pop()
            else:
                lst.append(bulbs[i])
        return lst
        