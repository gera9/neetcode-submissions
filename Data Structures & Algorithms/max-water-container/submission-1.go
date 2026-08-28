func maxArea(heights []int) int {
    var maxArea int

	l := 0
	r := len(heights) - 1
	for l < r {
		area := (r - l) * min(heights[l], heights[r])
		maxArea = max(maxArea, area)

		if heights[l] < heights[r] {
			l++
		} else {
			r--
		}
	}

	return maxArea
}
