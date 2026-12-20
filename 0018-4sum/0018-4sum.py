class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        new_num = []
        nums.sort()
        n = len(nums)

        for i in range(0,n-3):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            for j in range(i+1,n-2):
                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                k = j+1
                l = n-1

                while k < l:
                    total = nums[i]+nums[j]+nums[k]+nums[l]

                    if total == target:
                        new_num.append([nums[i],nums[j],nums[k],nums[l]])
                        k += 1
                        l -= 1

                        while k < l and nums[k] == nums[k-1]:
                            k += 1

                        while k < l and nums[l] == nums[l+1]:
                            l -= 1

                    elif total < target:
                        k += 1

                    else:
                        l -= 1

        return new_num