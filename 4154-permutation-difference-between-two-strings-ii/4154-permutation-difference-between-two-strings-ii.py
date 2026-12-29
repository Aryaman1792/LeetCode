class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        a=[]
        for i in range(len(s)):
            a.append([ord(s[i]),i])
        b=[]
        for j in range(len(t)):
            b.append([ord(t[j]),j])
        a.sort()
        b.sort()
        c=0
        for k in range(len(a)):
            c+=abs(a[k][1]-b[k][1])
        return c

        
        