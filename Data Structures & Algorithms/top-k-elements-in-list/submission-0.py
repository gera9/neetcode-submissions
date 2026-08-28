class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {
        # number: times it appeared
        }

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        groups = [[] for i in range(len(nums)+1)]

        for key, value in count.items():
            groups[value].append(key)

        res = []
        for i in range(len(groups)-1, 0, -1):
            group = groups[i]
            if not group:
                continue

            j = 0
            while k > 0 and j <= len(group)-1:
                res.append(group[j])
                j += 1
                k -= 1

        return res