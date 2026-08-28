class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        aux = set()

        for num in nums:
            if num in aux:
                return True

            aux.add(num)

        return False