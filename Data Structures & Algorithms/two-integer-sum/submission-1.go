func twoSum(nums []int, target int) []int {
    	aux := map[int]int{}

	for i, num := range nums {
		if idx, ok := aux[target-num]; ok {
			return []int{idx, i}
		}

		aux[num] = i
	}

	return []int{}
}
