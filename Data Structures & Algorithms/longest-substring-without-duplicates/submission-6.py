class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r, aux = 0, 0, set()
        longest = 0

        while r < len(s):
            if s[r] in aux:
                while s[r] in aux:
                    aux.remove(s[l])
                    l += 1
                
                aux.add(s[l])

            aux.add(s[r])
            
            longest = max(longest, len(aux))
            
            r += 1
        
        longest = max(longest, len(aux))

        return longest