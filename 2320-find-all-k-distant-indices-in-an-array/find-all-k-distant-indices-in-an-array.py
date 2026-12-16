class Solution(object):
    def findKDistantIndices(self, nums, key, k):
        """
        :type nums: List[int]
        :type key: int
        :type k: int
        :rtype: List[int]
        """
        new_list = []
        for i in range(0,len(nums)):
            for j in range(0, len(nums)):
                if abs(i-j) <= k and nums[j] == key:
                    new_list.append(i)
                    break

        return new_list
        