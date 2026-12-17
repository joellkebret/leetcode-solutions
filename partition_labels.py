class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last = {}
        res = []

        size = 0
        end = 0

        # Preprocessing: this finds the last position of each character in s
        for idx,char in enumerate(s):
            last[char] = idx

        for i in range(len(s)):
            end = max(end, last[s[i]])
            size += 1
            
            if i == end:
                res.append(size)
                size = 0

        return res


