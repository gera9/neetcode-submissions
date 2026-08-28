func isPalindrome(s string) bool {
    s = strings.ToLower(s)

	l := 0
	r := len(s) - 1

	for l < r {
		if !isAlphanumeric(s[l]) {
			l++
			continue
		}

		if !isAlphanumeric(s[r]) {
			r--
			continue
		}

		if s[l] != s[r] {
			return false
		}

		l++
		r--
	}

	return true
}
func isAlphanumeric(b byte) bool {
	return (b >= '0' && b <= '9') ||
		(b >= 'A' && b <= 'Z') ||
		(b >= 'a' && b <= 'z')
}
