class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        #get the first string and match against the others, stop when mismatch found 
        if not strs:
            return ""

        #set string 1 to be the prefix 
        prefix = strs[0]
        #compare from string 2 onwards 
        for s in strs[1:]:
            #reduce each letter from the end one by one until s starts with prefix
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        print(prefix)
        return prefix

solution = Solution()
strs = ["flower", "flow", "flight"]
result = solution.longestCommonPrefix(strs)