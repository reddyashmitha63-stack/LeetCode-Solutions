class Solution(object):
    def majorityElement(self, nums):
        count={}
        n=len(nums)
        ans=[]
        for i in range(n):
            count[nums[i]]=count.get(nums[i],0)+1
            if count[nums[i]]>n//3 and nums[i] not in ans:
                ans.append(nums[i])
        return ans