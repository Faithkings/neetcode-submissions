from collections import defaultdict
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
    
        num_count = defaultdict(int)
        n = len(nums)
        output = []

        for num in nums:
            num_count[num] += 1
        
        for key, value in num_count.items():
            if value > n // 3:
                output.append(key)

        return output                
        

        