class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        bucket = set()
        l = 0

        for r in range(len(nums)):
            if r-l > k: 
                bucket.remove(nums[l])
                l+=1

            if nums[r] in bucket: 
                return True
            else: bucket.add(nums[r])

        return False

        

