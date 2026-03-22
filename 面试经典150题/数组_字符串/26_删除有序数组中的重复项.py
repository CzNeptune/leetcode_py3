from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) <= 0:
            return 0
        i, j = 1, 1
        while j < len(nums):
            if nums[j] == nums[j - 1]:
                j += 1
                continue
            nums[i] = nums[j]
            i += 1
            j += 1
        return i


def run_test():
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    result = Solution().removeDuplicates(nums)
    print(nums)
    print(result)


if __name__ == '__main__':
    run_test()
