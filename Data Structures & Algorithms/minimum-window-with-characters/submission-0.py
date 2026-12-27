class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT=Counter(t)
        window={}
        need,have=len(countT),0
        l=0
        max_l=float('inf')
        for r in range(len(s)):
            if s[r] in countT:
                window[s[r]]=window.get(s[r],0)+1
                if window[s[r]]==countT[s[r]]:
                    have+=1
                while(need==have):
                    if r-l+1<max_l:
                        max_l=r-l+1
                        z,k=l,r
                    left=s[l]
                    if left in countT:
                        window[left]-=1
                        if window[left]<countT[left]:
                            have-=1
                    l+=1
        return s[z:k+1] if max_l!=float('inf') else ''
        