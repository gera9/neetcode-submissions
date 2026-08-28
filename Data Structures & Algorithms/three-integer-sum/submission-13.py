class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        n = len(nums)-1
        i,j,k = 0,1,n
        res = []

        while i < j:
            if i > 0 and nums[i] == nums[i-1]:
                i += 1
                continue

            j = i + 1
            k = n
            while j < k:
                total = nums[i] + nums[j] + nums[k]
# [-4, -1, -1, 0, 1, 2] -> [[-1,-1,2],[-1,0,1]]

                if total == 0:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    
                    while nums[j] == nums[j-1] and j < k:
                        j += 1
                elif total > 0:
                    k -= 1
                else:
                    j += 1

            i += 1
        return res