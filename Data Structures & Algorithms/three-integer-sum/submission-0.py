class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
       
        i, j, k = 0, 0, 0
        n = len(nums)-1
        aux = set()
       
        while i <= n:
            j = i + 1
            while j <= n:   
                k = j + 1
                while k <= n:
                    if nums[i] + nums[j] + nums[k] == 0:
                        new = (nums[i],nums[j],nums[k])
                        aux.add((nums[i],nums[j],nums[k]))
                    k +=1
                j += 1
            i += 1 

        res = []
        for triplet in aux:
            res.append(list(triplet))

        return res