class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row, col = len(matrix), len(matrix[0])

        # [
        #     [1,2,3,4],    - row 0
        #     [1,2,3,4],    - row 1
        #     [1,2,3,4]     - row 2
        # ]
        top, bot = 0, row-1
        while top <= bot:
            rowMiddle = (bot+top)//2
            if target < matrix[rowMiddle][0]:
                bot = rowMiddle-1
            elif target > matrix[rowMiddle][-1]:
                top = rowMiddle+1
            else: break
        print('pass')
        if top>bot: return False
        row = (top+bot)//2
        l,r = 0, col-1
        while l<=r:
            middle = (l+r)//2
            if target > matrix[row][middle]:
                l = middle+1
            elif target < matrix[row][middle]:
                r = middle-1
            else: return True

        return False