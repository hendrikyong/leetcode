class Solution:
    def maxArea(self, height: list[int]) -> int:
        #finding the largest area of water that can be contained
        #note that its not choosing the longest 2 lines to form the container because
        #the best pair of lines to form the container is not necessarily the longest 2 lines
        #the lines distance apart matters too 
        #return the maximum amount of water a container can store

        pass

solution = Solution()
height = [1,8,6,2,5,4,8,3,7]
#49, because 8-1 = 7(7 spaces apart width), 7*7(usable height) = 49
result = solution.maxArea(height)
print(result)