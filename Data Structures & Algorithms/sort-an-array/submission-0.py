class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # divide arr into smaller arrays until there is only one or none elements left then merge into sorted arr
        return self.mergesort(nums, 0, len(nums) - 1)

    def mergesort(self, nums, l, r):
        if r - l + 1 == 0:
            return []
        if r - l + 1 == 1:
            return [nums[l]]

        mid = (l + r) // 2
        left_sorted = self.mergesort(nums, l, mid)
        right_sorted = self.mergesort(nums, mid + 1, r)
        
        return self.merge(left_sorted, right_sorted)

    def merge(self, left_sorted, right_sorted):
        cur1, cur2 = 0, 0
        res = []
        while cur1 < len(left_sorted) and cur2 < len(right_sorted):
            if left_sorted[cur1] <= right_sorted[cur2]:
                res.append(left_sorted[cur1])
                cur1 += 1
            else:
                res.append(right_sorted[cur2])
                cur2 += 1
        
        while cur1 < len(left_sorted):
            res.append(left_sorted[cur1])
            cur1 += 1
        while cur2 < len(right_sorted):
            res.append(right_sorted[cur2])
            cur2 += 1
        
        return res

            

        
            