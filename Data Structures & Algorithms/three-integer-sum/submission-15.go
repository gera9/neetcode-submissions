import "slices"

func threeSum(nums []int) (res [][]int) {
    slices.Sort(nums)

    for i, num := range nums {
		if i > 0 && num == nums[i-1] {
			continue
		}

		l := i + 1
		r := len(nums) - 1

		for l < r {
			sum := num + nums[l] + nums[r]

			target := 0

			if sum < target {
				l++
			} else if sum > target {
				r--
			} else {
				res = append(res, []int{num, nums[l], nums[r]})
				l++
				for nums[l] == nums[l-1] && l < r {
					l++
				}
			}
		}
	}

	return res
}
