func topKFrequent(nums []int, k int) []int {
count := map[int]int{}
	for _, num := range nums {
		_, ok := count[num]
		if ok {
			count[num] += 1
			continue
		}

		count[num] = 1
	}

	buckets := make([][]int, len(nums))
	for num, freq := range count {
		buckets[freq-1] = append(buckets[freq-1], num)
	}

	res := []int{}

	for i := len(buckets) - 1; i >= 0; i-- {
		for _, num := range buckets[i] {
			if len(res) == k {
				break
			}

			res = append(res, num)
		}
	}

	return res
}
