class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # O(m)
        group = {}

        # O(m)
        for s in strs:
            order = [0] * 26  # from a to z # O(1)
            # O(n)
            for c in s:
                order[ord(c)-ord('a')] += 1

            key = tuple(order)
            value = group.get(key, [])
            value.append(s)
            group[key] = value

        return list(group.values())