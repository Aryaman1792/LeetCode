class Solution:
    def replaceDigits(self, s: str) -> str:
        s=list(s)
        for i in range(1,len(s),2):
            x,y=s[i-1],s[i]
            q=ord(x)
            y=int(y)
            w=q+y
            s[i]=chr(w)
        return "".join(s)

        