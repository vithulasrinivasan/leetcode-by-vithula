class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(sub)
        m = len(s)
        mapping = set(tuple(x) for x in mappings)
        for index in range(m - n + 1):
            rep = s[index:index+n]
            j = 0
            while j < n:
                if rep[j] == sub[j]:
                    j += 1
                elif (sub[j], rep[j]) in mapping:
                    j += 1
                else:
                    break

            if j == n:
                return True

        return False
