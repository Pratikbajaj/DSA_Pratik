class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count=0
        m = 0
        for i in nums:
            if i==0:
                m = max(m,count)
                count=0
            else:
                count+=1
        return max(m,count)