class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        a=[]
        a.append(edges[0][0])
        a.append(edges[0][1])
        if edges[1][0] in a:
            return edges[1][0]
        else:
            return edges[1][1]            
        