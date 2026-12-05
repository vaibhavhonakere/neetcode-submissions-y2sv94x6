class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        # find longest word in strs
        longest = float("inf")
        for s in strs:
            longest = min(longest, len(s))
        
        ret = ""
        # print(longest)
        for i in range(longest):
            for strs_index in range(1, len(strs)):
                if(strs[strs_index - 1][i] != strs[strs_index][i]):
                    return ret
            ret += strs[0][i]
            # print(ret)
        return ret

