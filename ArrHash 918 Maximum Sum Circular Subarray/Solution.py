'''
####################################################################################################
🧠 Intuition
There are two possible cases for the maximum sum subarray:

Case 1: The subarray does not wrap around.
* This is just the normal Kadane’s algorithm.
* Example: [5, -3, 5] → the subarray [5, -3, 5] (non-wrapping).

Case 2: The subarray wraps around.
* Think of it as taking the entire array sum minus the minimum subarray.
* Because if the *middle (minimum)* part is removed, the *outside* forms the wrapping subarray.
* Example: [5, -3, 5] → total sum = 7, min subarray = -3, so 7 - (-3) = 10.

So final answer = max(normal_kadane, total_sum - min_subarray_sum)

⚠️ Edge Case
If all numbers are negative,
then total_sum - min_subarray_sum = 0, which is invalid (empty subarray).
So we must return the result from normal Kadane in that case.

####################################################################################################
Time complexity:  O(n)				single pass
Space complexity: O(1)				constant space
####################################################################################################

                                        [5,     -3,     -2,     6,     -1,     4]
current_max_subarray_sum                 5       2       0      6       5      9
best_max_subarray_sum                    5       5       5      6       6      9
current_min_subarray_sum                 5      -3      -5      1      -1      3
best_min_subarray_sum                    5      -3      -5     -5      -5     -5
array_sum                                5       2       0      6       5      9

In this version, we don’t explicitly reset either running sum to 0.

Instead, each step decides whether to:
- start a new subarray at the current value, or
- extend the previous subarray.
      current_max = max(value, current_max + value)
      current_min = min(value, current_min + value)

For current_max:
- A negative previous sum is discarded when it hurts the next value.
- Example: current_max = -3, value = 5 → max(5, -3 + 5) = 5.
- So it effectively restarts at 5, not at 0.

For current_min:
- A positive previous sum is discarded when it hurts making the sum smaller.
- Example: current_min = 3, value = -5 → min(-5, 3 + -5) = -5.
- So it effectively restarts at -5, not at 0.

The sign of the current value alone doesn’t cause a reset. The comparison determines whether carrying the earlier partial sum is beneficial.

'''
class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        array_sum = 0
        current_max_subarray_sum = current_min_subarray_sum = 0
        best_max_subarray_sum = -float('inf')
        best_min_subarray_sum = float('inf')

        for value in nums:
            # Case 1: Kadane’s for max subarray
            current_max_subarray_sum = max(value, current_max_subarray_sum + value)
            best_max_subarray_sum = max(best_max_subarray_sum, current_max_subarray_sum)

            # Case 2: Kadane’s for min subarray
            current_min_subarray_sum = min(value, current_min_subarray_sum + value)
            best_min_subarray_sum = min(best_min_subarray_sum, current_min_subarray_sum)

            array_sum += value

        # If all numbers are negative, return the maximum single element
        if best_max_subarray_sum < 0:
            return best_max_subarray_sum

        # Otherwise, consider both cases
        return max(best_max_subarray_sum, array_sum - best_min_subarray_sum)

if __name__ == "__main__":
    solution = Solution()

    # Example cases
    print(solution.maxSubarraySumCircular([5, -3, -2, 6, -1, 4]))  # Example 1
    print(solution.maxSubarraySumCircular([1, -2, 3, -2]))  # Example 1
    print(solution.maxSubarraySumCircular([5, -3, 5]))  # Example 2
    print(solution.maxSubarraySumCircular([-3, -2, -3]))  # Example 3

    # Additional diverse cases
    print(solution.maxSubarraySumCircular([3, -1, 2, -1]))  # mix of positives and negatives
    print(solution.maxSubarraySumCircular([3, -2, 2, -3]))  # balanced positives and negatives
    print(solution.maxSubarraySumCircular([10, -12, 11, -5, 6]))  # alternating highs/lows
    print(solution.maxSubarraySumCircular([8, -1, -3, 8, -6, 7]))  # multiple wraps possible
    print(solution.maxSubarraySumCircular([-5, -1, -2]))  # all negatives, different from example
    print(solution.maxSubarraySumCircular([5]))  # single-element array (positive)
    print(solution.maxSubarraySumCircular([-5]))  # single-element array (negative)
    print(solution.maxSubarraySumCircular([10000, -30000, 10000, 10000]))  # large magnitudes