class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = 1
        res_left = [1]*len(nums)
        res_left[0]=prefix

        for i in range(1,len(nums)):
            prefix = res_left[i-1]
            res_left[i] = prefix * nums[i-1]

        suffix = 1 
        res_right = [1]*len(nums)
        res_right[len(nums)-1]=suffix

        for i in range(len(nums)-2,-1,-1):
            suffix = res_right[i+1]
            res_right[i]=suffix * nums[i+1]

        result = []

        for i in range(len(res_left)):
            result.append(res_left[i]*res_right[i])

        return result
        
            