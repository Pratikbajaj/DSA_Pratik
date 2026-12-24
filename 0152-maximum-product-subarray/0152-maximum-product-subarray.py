class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = nums[0]
        for i in range(len(nums)):
            product = 1
            for j in range(i, len(nums)):
                product *= nums[j]
                if max1 < product:
                    max1 = product

        return max1