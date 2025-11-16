class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # print(nums)
        # print(target)
        for i in range(0, (len(nums))):
            for j in range(i + 1, len(nums)):
                # if j <= len(nums)
                Additionsum = nums[i] + nums[j]
                # print(sum)
                if Additionsum == target:
                    # print(i,j)
                    # print(i)
                    # print(j)
                    # merge = i
                    # merged = []
                    # merged.append[i]
                    # merged.append[j]
                    merged = [i, j]
                    return [i, j]  # Return immediately
        return []  # fallback if no solution exists

# 1. Two Sum
# Easy
# Topics
# premium lock icon
# Companies
# Hint
# Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

# You may assume that each input would have exactly one solution, and you may not use the same element twice.

# You can return the answer in any order.

 

# Example 1:

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
# Example 2:

# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Example 3:

# Input: nums = [3,3], target = 6
# Output: [0,1]
 

# Constraints:

# 2 <= nums.length <= 104
# -109 <= nums[i] <= 109
# -109 <= target <= 109
Only one valid answer exists.
