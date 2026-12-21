class Solution:
    def rotate(self, nums: List[int], k: int):
        n = len(nums)
        k %= n

        def reverse(l, r):
            while l<r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 2

        reverse(0, n-1)
        reverse(0, k-1)
        reverse(k, n-1)

"""
reverse the entire array
then reverse the first k elements
then reverse rest of the elements
"""
