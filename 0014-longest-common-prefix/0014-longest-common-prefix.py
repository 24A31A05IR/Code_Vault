class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        commonprefix = ""
        minnx = len(min(strs,key = len))
        for i in range(minnx):
            for j in range(1,len(strs)):
                if strs[0][i] != strs[j][i]:
                    return commonprefix       
            commonprefix += strs[0][i]
        return commonprefix        
        
        