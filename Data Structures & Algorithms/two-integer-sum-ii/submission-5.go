func twoSum(numbers []int, target int) (res [2]int) {
		l := 0
	r := len(numbers) - 1

	for l <= r {
		sum := numbers[l] + numbers[r]

		if sum == target {
			return [2]int{l + 1, r + 1}
		}

		if sum < target {
			l++
		} else {
			r--
		}
	}

	return
}
