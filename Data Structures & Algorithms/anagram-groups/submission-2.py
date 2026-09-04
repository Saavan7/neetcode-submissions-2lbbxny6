class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=[]
        anagrams=defaultdict(list)
        for i in strs:
            w=[0]*26
            for j in i:
                w[ord(j)-ord('a')]+=1
            anagrams[tuple(w)].append(i)
        for v in anagrams.values():
            res.append(v)
        return res

        