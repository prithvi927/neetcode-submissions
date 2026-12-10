class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # prefix = 1
        # res_left = [1]*len(nums)
        # res_left[0]=prefix

        # for i in range(1,len(nums)):
        #     prefix = res_left[i-1]
        #     res_left[i] = prefix * nums[i-1]

        # suffix = 1 
        # res_right = [1]*len(nums)
        # res_right[len(nums)-1]=suffix

        # for i in range(len(nums)-2,-1,-1):
        #     suffix = res_right[i+1]
        #     res_right[i]=suffix * nums[i+1]

        # result = []

        # for i in range(len(res_left)):
        #     result.append(res_left[i]*res_right[i])

        # return result
        

# USING IF ELSE:

    #     n=len(nums)
    # # Prefix pass
    #     res_left = [1] * n
    #     for i in range(n):
    #         if i == 0:
    #             res_left[i] = 1
    #         else:
    #             prefix = res_left[i-1]
    #             res_left[i] = prefix * nums[i - 1]

    # # Suffix pass
    #     res_right = [1] * n
    #     for i in range(n - 1, -1, -1):
    #         if i == n - 1:
    #             res_right[i] = 1

    #         else:
    #             suffix = res_right[i+1]
    #             res_right[i] = suffix * nums[i + 1]

    #     # Combine
    #     result = []
    #     for i in range(n):
    #         result.append(res_left[i] * res_right[i])

    #     return result


    # PREFIX SUFFIX OPTIMAL :

        # n = len(nums)

        # res = [1]*n 

        # prefix = 1
        # suffix = 1

        # for i in range(n):

        #     res[i] = prefix

        #     prefix = prefix*nums[i]

        # for i in range(n-1,-1,-1):

        #     res[i] = res[i]*suffix

        #     suffix = suffix*nums[i]

        # return res

    #PREFIX  SUFFIX OPTIMAL WITH A DIFFERENT FORMULA OF i traversal
        # n = len(nums)

        # res = [1]*n 

        # prefix = 1
        # suffix = 1

        # for i in range(n):

        #     res[i] = prefix

        #     prefix = prefix*nums[i]

        # for i in range(n):

        #     res[n-i-1] = res[n-i-1]*suffix

        #     suffix = suffix*nums[n-i-1]

        # return res



#PREFIX SUFFIX BY DIVISION METHOD :

        # prod,zero_cnt=1,0

        # for num in nums:
        #     if num:
        #         prod=prod*num
        #     else:
        #         zero_cnt=zero_cnt+1

        # if zero_cnt>1:
        #     return [0]*(len(nums))

        # res = [0]*len(nums)
        # for i,c in enumerate(nums):
        #     if zero_cnt:res[i]=0 if c else prod
        #     else:
        #         res[i]=prod//c
        
        # return res 


# prefix suffix longer version:

        prod,zero_cnt=1,0

        for num in nums:
            if num:
                prod=prod*num
            else:
                zero_cnt=zero_cnt+1

        if zero_cnt>1:
            return [0]*(len(nums))

        res = [0]*len(nums)
        for i,c in enumerate(nums):
            if zero_cnt:
                if c:
                    res[i]=0
                else:
                    res[i]=prod
            else:
                res[i]=prod//c
        
        return res





            