func minEatingSpeed(piles []int, h int) ( int) {
  	l := 1
	r := -1
	for _, pile := range piles {
		r = max(r, pile)
	}
	res := r

	for l <= r {
			m := (l + r) / 2

		hours := 0
		for _, pile := range piles {
			hours += int(math.Ceil(float64(pile) / float64(m)))
		}

		if hours <= h {
			res = min(res, m)
			r = m - 1
		} else {
			l = m + 1
		}
	}

	return res
}
