class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        result = []
        for i in range(len(nums)):
            first = nums[i]
            for j in range(i + 1, len(nums)):
                second = nums[j]
                complement = -(first + second)
                if complement in nums[j + 1:]:
                    print(f"Found triplet: {first}, {second}, {complement}")
                    triplet = sorted([first, second, complement])

                    if triplet not in result:
                        result.append(triplet)
        print(result)
        return result

solution = Solution()
nums = [-1, 0, 1, 2, -1, -4]
result = solution.threeSum(nums)