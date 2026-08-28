class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_n = len(s)
        t_n = len(t)

        if s_n != t_n:
            return False

        code = [0] * 26
        for i in range(len(s)):

            pos = ord('a') - ord(s[i])
            code[pos] += 1

            pos = ord('a') - ord(t[i])
            code[pos] += -1

        for v in code:
            if v != 0:
                return False

        return True