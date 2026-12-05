class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        
        l = 0
        res = k
        reColor =0
        
        for r in range(len(blocks)):
            if blocks[r] == "W":
                reColor+=1
            if r-l+1== k:
                res = min(res, reColor)
                if blocks[l] == "W":
                    reColor-=1

                l+=1

                
            print(l,r, res)

        
        return res