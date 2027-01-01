class Solution(object):
    def majorityElement(self, nums):
        can1=None
        can2=None
        count1=0
        count2=0

        for num in nums:
            if num==can1:
                count1+=1
            elif num==can2:
                count2+=1
            elif count1==0:
                can1=num
                count1=1
            elif count2==0:
                can2=num
                count2=1
            else:
                count1-=1
                count2-=1

        ans=[]
        thres=len(nums)//3
        if nums.count(can1)>thres:
            ans.append(can1)
        if nums.count(can2)>thres:
            ans.append(can2)

        return ans