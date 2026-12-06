class Solution:
    def rob(self, nums: List[int], memo:dict=None) -> int:
        if memo is None:
            memo={}
        if len(nums) in memo.keys():
            return memo[len(nums)]
        if not nums:
            return 0
        if len(nums)<=2:
            return max(nums)

        
        maxr=0
        for i in range(len(nums)):
            
            result = nums[i]+ self.rob(nums[i+2:], memo)
            
            if result>maxr:
                maxr=result
        memo[len(nums)]=maxr
        return maxr


        