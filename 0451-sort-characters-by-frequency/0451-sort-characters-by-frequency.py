class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch,0) + 1
        l2 = sorted(freq.items(),key=lambda x:x[1],reverse = True)

        result = []
        for ch,count in l2:
            result.append(ch*count)
        return "".join(result)