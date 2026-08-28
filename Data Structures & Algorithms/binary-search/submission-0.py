class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def helper(nums: List[int], target: int, l: int, r: int) -> int:
            if r < l:
                return -1
            
            m = l + (r - l) // 2

            if target == nums[m]:
                return m

            if target < nums[m]:
                return helper(nums, target, l, m-1)
            
           
            return helper(nums, target, m+1, r)
            
            return -1
        
        return helper(nums, target, 0, len(nums)-1)