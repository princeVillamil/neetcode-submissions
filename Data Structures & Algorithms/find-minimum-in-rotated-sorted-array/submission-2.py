class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        res=nums[0]
        l, r = 0, len(nums)-1
        print((l+r)//2)
        while l<=r:
            if nums[l]<nums[r]:
                return min(res,nums[l])
            middle = (l+r)//2
            if nums[middle] >= nums[l]:
                l = middle+1
            else: 
                r = middle-1
            # print(res)
            res = min(res, nums[middle])

        return res

        