class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        
        longest = 0
        for i in range(len(s)):
            if nums[i] - 1 not in s:
                next_val = nums[i] + 1
                count = 1
                
                while (next_val in s):
                    count += 1
                    next_val += 1
                
                longest = max(longest, count)
            else:
                next_val = nums[i] - 1
                count = 1

                while (next_val in s):
                    count += 1
                    next_val -= 1

                longest = max(longest, count)

        return longest