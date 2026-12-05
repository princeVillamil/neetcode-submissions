class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1
        res = len(nums)

        while l<=r:
            middle = (l+r) // 2
            if nums[middle] > target:
                res = middle
                r=middle-1
            elif target > nums[middle]:
                l=middle+1
            else: return middle

            print(middle)

            
        
        return res