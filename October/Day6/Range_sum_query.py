class NumArray:

    def __init__(self, nums: list[int]):
        self.prefix = [0]
        for i in range(len(nums)):
            self.prefix.append(self.prefix[i] + nums[i])

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right+1] - self.prefix[left]
"""
make a running sum with a leading 0 index 
then to find sum between range l,r

s(l,r) = prefix[r+1] - prefix[l]
"""