func maxProfit(prices []int) int {
	profit := 0

	l := 0
	r := 1

	for r < len(prices) {
		if prices[l] >= prices[r] {
			l = r
			r++
		} else {
			profit = max(profit, prices[r]-prices[l])
			r++
		}
	}

	return profit
}
