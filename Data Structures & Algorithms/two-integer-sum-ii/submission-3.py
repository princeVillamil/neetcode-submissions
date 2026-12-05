class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        for outer in range(len(numbers)):
            for inner in range(len(numbers)):

                if outer == inner: continue
                if numbers[outer]+numbers[inner] == target: 
                    print(numbers[outer],numbers[inner],outer, inner)
                    return [outer+1, inner+1]
            