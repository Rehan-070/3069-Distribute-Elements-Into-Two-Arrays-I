# class Solution:
#     def resultArray(self, nums: List[int]) -> List[int]:
#         a=[]
#         b=[]
#         for i in range(len(nums)):
#             if i%2==0:
#                 a.append(nums[i])
#             else:
#                 if i==len(nums):
#                     if a[-1]>b[-1]:
#                         a.append(nums[i])
#                     else:
#                         b.append(nums[i])
#                 else:
#                     b.append(nums[i])
#         return a+b

class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        a = [nums[0]]
        b = [nums[1]]

        for i in range(2, len(nums)):
            if a[-1] > b[-1]:
                a.append(nums[i])
            else:
                b.append(nums[i])

        return a + b
