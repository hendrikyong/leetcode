class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        result = []
        nums.sort() #[-4, -1, -1, 0, 1, 2]
        for i in range(len(nums) - 2):
            #this is because if the first number selected is >0 this means that all numbers after it is also >0 
            #because we sorted it
            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1
                else:
                    right -= 1
        #print(result)
        return result

solution = Solution()
nums = [-1, 0, 1, 2, -1, -4]
result = solution.threeSum(nums)