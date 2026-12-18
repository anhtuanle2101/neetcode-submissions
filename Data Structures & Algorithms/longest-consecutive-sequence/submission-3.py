class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        res = 0
        for num in nums:
            if num not in s:
                s.add(num)
    
        for num in nums:
            cur = num
            if cur - 1 not in s:
                counter = 1
                while cur + 1 in s:
                    counter += 1
                    cur += 1
                res = max(res, counter)

        return res