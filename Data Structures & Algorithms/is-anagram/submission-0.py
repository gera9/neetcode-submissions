class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_freq = {}
        for v in s:
            count = s_freq.get(v, None)

            if count is None:
                s_freq[v] = 0
                continue

            s_freq[v] = s_freq[v]+1

        t_freq = {}
        for v in t:
            count = t_freq.get(v, None)

            if count is None:
                t_freq[v] = 0
                continue

            t_freq[v] = t_freq[v]+1

        return s_freq == t_freq