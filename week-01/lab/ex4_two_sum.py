"""Exercise 4 - Two Sum in O(N) time, O(N) space, single pass with a dict."""


def two_sum(nums, target):
    """Return [i, j] (i < j) with nums[i] + nums[j] == target, or None."""
    seen = {}  # value -> index
    for j, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], j]
        if num not in seen:  # keep the earliest index for duplicates
            seen[num] = j
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]          # basic case
    assert two_sum([], 5) is None                         # empty list
    assert two_sum([1], 2) is None                        # single element
    assert two_sum([1, 2, 3], 100) is None                # no solution
    assert two_sum([-3, 4, 3, 90], 0) == [0, 2]           # negative numbers
    assert two_sum([3, 3], 6) == [0, 1]                   # same value twice
    assert two_sum([3, 2, 4], 6) == [1, 2]                # must not reuse index 0
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]             # zeros
    print("All tests passed")
