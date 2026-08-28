class Solution:
    def insertion_sort(self, buckets: List[List[int]]) -> None:
        for i in range(1, len(buckets)):
            key = buckets[i]
            j = i-1

            while j >= 0 and len(buckets[j]) < len(key):
                buckets[j+1] = buckets[j]
                j -= 1
            buckets[j+1] = key

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        buckets = {}

        for num in nums:
            if num in buckets:
                buckets[num].append(num)
            else:
                buckets[num] = [num]

        sorted_buckets = list(buckets.values())
        self.insertion_sort(sorted_buckets)

        res, i = [], 1
        for bucket in sorted_buckets:
            if i > k:
                break

            res.append(bucket[0])

            i += 1

        return res