class Solution:
    def maxArea(self, heights: List[int]) -> int:
        m,l,r=0,0,len(heights)-1
        while(l<r):
            m=max(m,(r-l)*min(heights[l],heights[r]))
            if heights[l]>heights[r]:
                r-=1
            else:
                l+=1
        return m

        