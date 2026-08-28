func findMin(nums []int) int {
m := 0
	for i := 1; i < len(nums)-1; i++ {
		if nums[i-1] > nums[i] {
			m = i - 1
			break
		}
	}

	res := math.MaxInt
	l := 0
	r := len(nums) - 1

	for l <= r {
		res = min(res, nums[l])

		if nums[m] >= nums[l] {
			l = m + 1
		} else if nums[m] <= nums[l] {
			r = m - 1
		}

		m = l
	}

	return res
}
