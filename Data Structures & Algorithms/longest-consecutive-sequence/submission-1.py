class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSorted = sorted(set(nums))
        res=0
        counter=1

        for i in range(len(numsSorted)):
            if numsSorted[i]==numsSorted[i-1]+1:
                counter+=1
            else: counter=1

            res=max(res, counter)

        return res
