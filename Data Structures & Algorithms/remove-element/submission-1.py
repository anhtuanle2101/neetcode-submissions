class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k, nxt = 0, 0
        while nxt < len(nums):
            while nxt < len(nums) and nums[nxt] == val:
                nxt += 1
            if nxt == len(nums):
                return k 
            nums[k] = nums[nxt]
            k += 1
            nxt += 1

        return k 