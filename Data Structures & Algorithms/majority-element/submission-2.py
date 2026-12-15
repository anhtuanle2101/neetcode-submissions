class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = 1
        maj_element = nums[0]
        for i in range(1, len(nums)):
            next_num = nums[i]
            if next_num != maj_element:
                counter -= 1
                if counter == 0:
                    maj_element = next_num
                    counter = 1
            else:
                counter +=1
            
            
        return maj_element