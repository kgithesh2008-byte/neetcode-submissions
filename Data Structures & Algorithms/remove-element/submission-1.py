class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        main=[]
        for i in nums:
            if i==val:
                pass
            else:
                main.append(i)
        nums[:]=main
        l=len(nums)
        return l