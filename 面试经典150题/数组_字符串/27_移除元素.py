from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i, j = 0, len(nums) - 1
        while i <= j:
            if nums[j] == val:
                j -= 1
                continue
            if nums[i] == val:
                nums[i], nums[j] = nums[j], nums[i]
                j -= 1
            i += 1
        return i


def run_test():
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    val = 2
    result = Solution().removeElement(nums, val)
    print(nums)
    print(result)


if __name__ == '__main__':
    run_test()
