class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_freq = [0]*26
        for v in s1:
            s1_freq[ord('z')-ord(v)] += 1

        print(s1_freq)

        l, r, n = 0, len(s1), len(s2)

        while r <= n:
            freq = [0]*26
            for i in range(l, r):
                freq[ord('z')-ord(s2[i])] += 1

            if freq == s1_freq:
                return True

            l += 1
            r += 1

        return False