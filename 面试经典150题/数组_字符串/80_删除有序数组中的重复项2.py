from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) <= 2:
            return len(nums)
        i, j = 1, 1
        cnt = 1
        while j < len(nums):
            if nums[j] == nums[j - 1]:
                cnt += 1
            else:
                cnt = 1
            if cnt <= 2:
                nums[i] = nums[j]
                i += 1
                j += 1
            else:
                j += 1
        return i


def run_test():
    nums = [1, 1, 1, 2, 2, 3]
    result = Solution().removeDuplicates(nums)
    print(nums)
    print(result)


if __name__ == '__main__':
    run_test()
