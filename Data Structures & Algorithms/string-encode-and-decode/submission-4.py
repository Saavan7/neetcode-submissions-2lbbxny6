class Solution:
    def encode(self, strs: List[str]) -> str:
        res=[]
        for i in strs:
            res.append(str(len(i)))
            res.append('#')
            res.append(i)
        return ''.join(res)
        #  "5#Hello5#World"

    def decode(self, s: str) -> List[str]:
        l=[]
        i=0
        while(i<len(s)):
            j=i
            while(s[j]!='#'):
                j+=1
            n=int(s[i:j])
            l.append(s[j+1:j+1+n])
            i=j+n+1
        return l
