func groupAnagrams(strs []string) [][]string {
	groups := map[[25]int][]string{}

	for _, s := range strs {
		count := countChatacters(s)

		_, ok := groups[count]
		if ok {
			groups[count] = append(groups[count], s)
			continue
		}

		groups[count] = []string{s}
	}

	res := make([][]string, 0, len(groups))
	for _, group := range groups {
		res = append(res, group)
	}

	return res
}


func countChatacters(str string) (count [25]int) {
	for _, s := range str {
		count[s-97] += 1
	}

	return
}
