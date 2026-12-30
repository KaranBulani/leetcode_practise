'''

1. Problem understanding

Given an array nums, generate every possible subset and calculate the XOR of its elements.
Return the sum of XOR totals of all subsets.

Example:
nums = [1, 3]


All possible subsets:

| Subset   | XOR       |
| -------- | --------- |
|  []      | 0         |
|  [1]     | 1         |
|  [3]     | 3         |
|  [1, 3]  | 1 ^ 3 = 2 |

Answer:
 0 + 1 + 3 + 2 = 6

######################################################################################################################################################################
2. DFS / Backtracking solution

At every index, we have two choices:

1. Exclude the current element.
2. Include the current element.

Instead of storing all subsets, we can maintain the XOR total of the current subset.

class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        def dfs(i, curr_xor):
            # Base case
            if i == len(nums):
                return curr_xor

            # Choice 1: Exclude nums[i]
            exclude = dfs(i + 1, curr_xor)

            # Choice 2: Include nums[i]
            include = dfs(i + 1, curr_xor ^ nums[i])

            return exclude + include

        return dfs(0, 0)


######################################################################################################################################################################
3. Dry run

Input:
nums = [1, 3]

Let's visualize the recursion tree.

## DFS recursion tree

dfs(0, 0)
XOR = 0

├── dfs(1, 0)
│   └── Exclude 1
│   │
│   ├── dfs(2, 0)
│   │   └── Exclude index - 2 ➜ XOR = 0
│   │
│   └── dfs(2, 3)
│       └── include index - 2 ➜ XOR = 3
│
└── dfs(1, 1)
    └── Include 1
    │
    ├── dfs(2, 1)
    │   └── Exclude index - 2 ➜ XOR = 1
    │
    └── dfs(2, 2)
        └── XOR = 2

Final calculation
 0 + 3 + 1 + 2 = 6

Notice:
- Excluding an element keeps curr_xor unchanged.
- Including an element updates it using XOR.
- Once we reach the end, we return the XOR total for that subset.

######################################################################################################################################################################
4. Complexity analysis

For every element, we have two choices.

Therefore, the number of leaf nodes is:
 2^N

| Complexity | Value        | Explanation        |
| ---------- | ------------ | ------------------ |
| Time       |    O(2^N)    | Visit every subset |
| Space      |    O(N)      | Recursion stack    |

We don't need to store subsets, which saves additional memory.

######################################################################################################################################################################
5. Mathematical optimization O(N)

There is an interesting property of XOR that lets us solve this without DFS.
Observation: Every bit that is set in at least one array element will be set in exactly half of all subset XOR totals.

Why?

Consider:
    nums = [1, 3]

Binary representations:
    1 = 01
    3 = 11

The bitwise OR is:
    01
    11
    --
    11

So:
    OR = 3

There are 2^N subsets. Each set bit in the OR appears in exactly half of the subset XOR totals.
Therefore:
    Answer = (OR of all elements) × 2^{N-1}

Python implementation:

class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        result = 0
        for num in nums:
            result |= num

        return result * (1 << (len(nums) - 1))

For [1, 3]:

 3 × 2^{2-1} =  6

Complexity:

- Time: O(N)
- Space: O(1)

######################################################################################################################################################################
6. What should you remember?

For this problem, there are two useful approaches:

1. DFS: Include/exclude each element and accumulate XOR. This is the natural backtracking solution.
2. Bit manipulation: Every bit present in the OR contributes to exactly half of all subset XOR totals.

I'd recommend understanding the DFS solution first. The mathematical optimization is a nice example of how looking at individual bits can eliminate the need to enumerate subsets.
'''
class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        pass

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # LeetCode Examples
        ([1, 3], 6),
        ([5, 1, 6], 28),
        ([3, 4, 5, 6, 7, 8], 480),

        # Edge Cases
        ([1], 1),
        ([5], 5),
        ([0], 0),
        ([1, 1], 2),
        ([2, 2], 4),
        ([7, 7, 7], 28),

        # Different combinations
        ([1, 2], 6),
        ([1, 2, 3], 12),
        ([4, 5, 6], 28),
        ([10, 20], 60),
        ([1, 2, 4, 8], 60),

        # Larger inputs
        ([1] * 12, 6144),
        ([20] * 12, 122880),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 6144),
    ]

    for nums, expected in test_cases:
        result = solution.subsetXORSum(nums)

        status = "PASS" if result == expected else "FAIL"

        print(
            f"{status} | "
            f"Input: {nums} | "
            f"Output: {result} | "
            f"Expected: {expected}"
        )