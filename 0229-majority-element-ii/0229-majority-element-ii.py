class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        freq = {}
        ans = []
        n = len(nums)
        for i in nums:
            freq[i] = freq.get(i,0) + 1

        for i in freq:
            if freq[i] > n//3 :
                ans.append(i)

        return ans         