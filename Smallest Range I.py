class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        ans=0
        mini=min(nums)
        maxi=max(nums)
        ans=(maxi-k)-(mini+k)
        if ans<0:
            return 0
        return ans
