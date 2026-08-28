func groupAnagrams(strs []string) (res [][]string) {
    groups := map[[26]int][]string{}
    
    for _, s := range strs {
        group := generateGroup(s)

        _, ok  := groups[group]
        if !ok {
            groups[group] = []string{s}
            continue
        }

        groups[group] = append(groups[group], s)
    }

    for _, group := range groups {
        res = append(res, group)
    }

    return
}

func generateGroup(s string) (res [26]int) {
    for _, char := range s {
        idx := int(char-'a')
        res[idx] = res[idx] + 1
    }
    return
}