func search(nums []int, target int) int {
l := 0
	r := len(nums) - 1

	for l <= r {
		m := l + (r-l)/2

		if target == nums[m] {
			return m
		}

		// left sorted portion
		if nums[l] <= nums[m] {
			if target > nums[m] || target < nums[l] {
				l = m + 1
			} else {
				r = m - 1
			}
			// right sorted portion
		} else {
			if target < nums[m] || target > nums[r] {
				r = m - 1
			} else {
				l = m + 1
			}
		}
	}

	return -1

}
