func isAnagram(s string, t string) bool {
    lengthS := len(s)
    lengthT := len(t)

    if lengthS != lengthT {
        return false
    }

    asciiS := [26]int{}
    asciiT := [26]int{}
    for i := range lengthS {
        idxS := int(s[i] - 'a')
        idxT := int(t[i] - 'a')
        
        asciiS[idxS] = asciiS[idxS] + 1
        asciiT[idxT] = asciiT[idxT] + 1
    }

    for i := range 26 {
        if asciiS[i] != asciiT[i] {
            return false
        }
    }


    return true
}
