from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        r1, r2 = m - 1, n - 1
        w = m + n - 1
        while True:
            if r2 < 0:
                break
            if r1 < 0:
                nums1[w] = nums2[r2]
                r2 -= 1
            elif nums1[r1] >= nums2[r2]:
                nums1[w] = nums1[r1]
                r1 -= 1
            else:
                nums1[w] = nums2[r2]
                r2 -= 1
            w -= 1


def run_test():
    nums1 = [1, 2, 3, 0, 0, 0]
    m = 3
    nums2 = [2, 5, 6]
    n = 3
    Solution().merge(nums1, m, nums2, n)
    print(nums1)


if __name__ == '__main__':
    run_test()
