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
