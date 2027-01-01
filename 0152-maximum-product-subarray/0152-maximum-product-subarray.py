class Solution(object):
    def maxProduct(self, nums):
        curr_max=nums[0]
        curr_min=nums[0]
        maxi=nums[0]
        n=len(nums)
        for i in range(1,n):
            prev_max = curr_max
            prev_min = curr_min
            curr_max=max(nums[i],nums[i]*prev_max,nums[i]*prev_min)
            curr_min=min(nums[i],nums[i]*prev_max,nums[i]*prev_min)
            maxi=max(maxi,curr_max)
        return maxi
