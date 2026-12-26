class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        #start with inf so that the first sum is always closer 
        closest_sum = float('inf')
        #same as 3sum
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                #get the current sum and compare it to target
                current_sum = nums[i] + nums[left] + nums[right]
                if abs(current_sum - target) < abs(closest_sum - target):
                    closest_sum = current_sum

                #if too small increase it 
                if current_sum < target:
                    left += 1
                #too big decrease it 
                elif current_sum > target:
                    right -= 1
                #exact target found 
                else:
                    return current_sum
        
        return closest_sum

solution = Solution()
nums = [-1,2,1,-4]
target = 1
result = solution.threeSumClosest(nums, target)