func characterReplacement(s string, k int) int {
	count := map[rune]int{}
	l := 0
	r := 0
	res := 0

	for r < len(s) {
		_, exists := count[rune(s[r])]
		if !exists {
			count[rune(s[r])] = 1
		} else {
			count[rune(s[r])]++
		}

		m := mode(count)
		available := ((r - l) - m) + 1
		if available > k {
			count[rune(s[l])]--
			l++
		}

		res = max(res, r-l+1)
		r++
	}

	return res
}

func mode(count map[rune]int) int {
	mode := 0
	for _, times := range count {
		mode = max(mode, times)
	}

	return mode
}
