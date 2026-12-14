class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq = {}

        unique = {}

        for x in arr:
            freq[x] = freq.get(x,0)+1

        count = list(freq.values())

        return len(count) == len(set(count))


