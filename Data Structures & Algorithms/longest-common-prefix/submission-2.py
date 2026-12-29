class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        found=False
        common=""
        for i in range(1,len(strs[0])+1):
            common=strs[0][:i]
            for j in range(1,len(strs)):
                if common!=strs[j][:i]:
                    found=True
                    if len(common)==1:
                        common=""
                    else:
                        common=strs[0][:(i-1)]
                    break
            if found:
                break
        return common
            

