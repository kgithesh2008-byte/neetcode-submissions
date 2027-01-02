class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        cnt=[0,0,0]
        for i in range(3):
            pcnt=cnt[i]
            for j in nums:
                if i==j:
                    cnt[i]+=1
        pcnt=0
        for i in range(3):
            for k in range(pcnt,pcnt+cnt[i]):
                nums[k]=i
            pcnt+=cnt[i]
         
                

           

        
        