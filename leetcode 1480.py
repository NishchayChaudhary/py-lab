class Solution(object):
    def runningSum(self, nums):
       sum=0
       result=[]
       for i in nums:
            sum+=i
            result.append(sum)
       return result    
nums=list(map(int,input().split()))
sol=Solution()
output=sol.runningSum(nums)

print(output)
