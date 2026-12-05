class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let bucket = {}

        for(let num in nums){
            if(!bucket[nums[num]]) bucket[nums[num]] = 1
            else return true
        }
        return false
    }
}
