func lengthOfLongestSubstring(s string) int {
		unique := map[byte]struct{}{}

	l := 0
	r := 0
	res := 0

	for r < len(s) {
		for {
			if _, exists := unique[s[r]]; !exists {
				break
			}
			delete(unique, s[l])
			l++
		}

		unique[s[r]] = struct{}{}
		res = max(res, r-l+1)
		r++
	}

	return res
}
