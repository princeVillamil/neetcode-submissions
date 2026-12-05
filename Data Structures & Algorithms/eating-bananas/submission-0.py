class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l, r = 1, max(piles)
        res = r
        while l<=r:
            middleRange = (l+r)//2
            bannaPer = 0
            for pile in piles:
                bannaPer += math.ceil(pile / middleRange)

            if bannaPer <= h:
                res = min(res, middleRange)
                r = middleRange-1
            else:
                l = middleRange+1
            
        
        return res


        return 1