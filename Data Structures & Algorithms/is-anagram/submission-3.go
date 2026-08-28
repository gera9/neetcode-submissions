func isAnagram(s string, t string) bool {
    lengthS := len(s)
    lengthT := len(t)

    if lengthS != lengthT {
        return false
    }

    ascii := [26]int{}
    for i := range lengthS {
        idx := int(s[i] - 'a')
        ascii[idx] = ascii[idx] + 1
        
        idx = int(t[i] - 'a')
        ascii[idx] = ascii[idx] - 1
    }

    for _, v := range ascii {
        if v != 0 {
            return false
        }
    }


    return true
}
