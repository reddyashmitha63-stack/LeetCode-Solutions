class Solution(object):
    def majorityElement(self, nums):
        n=len(nums)
        count={}
        for i in range(n):
            count[nums[i]]=count.get(nums[i],0)+1
            if count[nums[i]]>n//2:
                return nums[i]