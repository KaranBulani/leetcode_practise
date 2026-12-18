'''
1. Understanding the problem

Given three strings:
- s1
- s2
- s3

We need to determine whether s3 can be formed by interleaving s1 and s2.

Interleaving means:
- We can take characters from either s1 or s2.
- We must preserve the original character order within each string.
- We cannot skip or rearrange characters.

Example:
   s1 = "aab"
   s2 = "axy"
   s3 = "aaxaby"

One possible interleaving:
   s1: a   a   b
   s2:   a   x   y

   s3: a a x a b y

The relative order of characters from each original string is preserved.

### Important observation

The length of s3 must equal the combined lengths of s1 and s2.
   len(s1) + len(s2) == len(s3)

If this condition is false, the answer is immediately False.

######################################################################################################################################################################

You don't need to explicitly check |n - m| <= 1 in your DP solution.

Why?
   Because the DP solution processes characters one at a time, maintaining the relative order of characters from both strings.

At every step, you choose the next character from either s1 or s2.

For example:
   s1 = "ab"
   s2 = "cd"
   s3 = "acbd"

You can construct:
   a (s1)
   c (s2)
   b (s1)
   d (s2)

This corresponds to:
   s1 = "a" + "b"   (n = 2)
   s2 = "c" + "d"   (m = 2)

The DP naturally handles valid interleavings without explicitly calculating n and m.
Key takeaway: |n - m| <= 1 ensures that the two strings' substrings alternate, with one string potentially having one extra substring. It is a mathematical description of interleaving, not an additional condition you need to implement separately.

Inshort, if one string is broken into n parts then other will have to be n - 1 or n or n + 1 parts " _ s1 _ s2 _ s3 _ ", hence meeting above condition.

######################################################################################################################################################################

How are we repeating the work?

Example:
   s1 = "ab"
   s2 = "ab"
   s3 = "aabb"

Initial State: (0, 0)
At each state, we have two choices:
1. Take the next character from s1 → (i+1, j)
2. Take the next character from s2 → (i, j+1)

                              (0, 0)
                              /      \
                     Take from s1  Take from s2
                           /              \
                        (1, 0)            (0, 1)
                     /      \          /      \
               Take s1      Take s2  Take s1   Take s2
                  /             \       /          \
               (2, 0)          (1, 1) (1, 1)      (0, 2)
                                    \   /
                                    \ /
                              REPEATED STATE
                                 (1, 1)

### Why is (1, 1) repeated?

There are two different paths to reach (1, 1).

Path 1:
- Start at (0, 0)
- Take character from s1 → (1, 0)
- Take character from s2 → (1, 1)

Path 2:
- Start at (0, 0)
- Take character from s2 → (0, 1)
- Take character from s1 → (1, 1)

Both paths reach the same state (1, 1).

### Conclusion

At state (1, 1):
- We have consumed 1 character from s1.
- We have consumed 1 character from s2.
- We have consumed 2 characters from s3.
- The next character to match is s3[2].

Regardless of the path taken to reach (1, 1), the remaining problem is identical.
Therefore, we only need to calculate this state once and reuse its result using memoization.
This is called Overlapping Subproblems.

######################################################################################################################################################################
2. Top-Down DP (Recursion + Memoization)

DP state definition
   Let:
      dp(i, j)

   Represent whether s3[i + j:] can be formed using:
      s1[i:]
      s2[j:]

   In other words:
   - i represents the current index in s1.
   - j represents the current index in s2.
   - i + j represents the current index in s3.

Why is the index in s3 equal to i + j?
   Because we must have consumed exactly i characters from s1 and j characters from s2.
   Therefore, the total number of consumed characters is i + j.

### Transitions

At every state, we have two choices.

Choice 1: Take the character from s1
   If:
      s1[i] == s3[i + j]
   We can move to:
      dp(i + 1, j)

Choice 2: Take the character from s2
   If:
      s2[j] == s3[i + j]
   We can move to:
      dp(i, j + 1)

We return True if either choice produces a valid interleaving.

Mathematically:
   dp(i, j) = dp(i + 1, j) if s1[i] = s3[i + j]
              dp(i, j + 1) if s2[j] = s3[i + j]

The two choices are combined using logical OR.

### Base case

If both strings are completely consumed:
   i == len(s1) and j == len(s2)
We have successfully constructed s3.
Return True.

### Python implementation

from functools import lru_cache

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        if len(s1) + len(s2) != len(s3):
            return False

        @lru_cache(None)
        def dp(i, j):

            if i == len(s1) and j == len(s2): # or i + j == len(s3):
                return True

            k = i + j
            take_s1 = False
            take_s2 = False

            if i < len(s1) and s1[i] == s3[k]:
                take_s1 = dp(i + 1, j)

            if j < len(s2) and s2[j] == s3[k]:
                take_s2 = dp(i, j + 1)

            return take_s1 or take_s2

        return dp(0, 0)


### Complexity analysis

Let:
   m = len(s1)
   n = len(s2)

Time Complexity: O(m * n)

   There are at most:      (m + 1) * (n + 1)   unique states.

   Each state performs at most two constant-time transitions.
   Memoization ensures that each state is calculated only once.

Space Complexity: O(m * n)
The memoization cache can store up to (m + 1) * (n + 1) states.

The recursion stack can also reach O(m + n).
Therefore, overall space complexity is O(m * n).

SAME DP DEFINTION BUT BOTTOM UP

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False

        dp = [[False] * (n + 1) for _ in range(m + 1)]

        # Base case
        dp[m][n] = True

        # Fill from bottom-right to top-left
        for i in range(m, -1, -1):
            for j in range(n, -1, -1):

                if i == m and j == n:
                    continue

                k = i + j

                take_s1 = ( i < m and s1[i] == s3[k] and dp[i + 1][j] )
                take_s2 = ( j < n and s2[j] == s3[k] and dp[i][j + 1] )
                dp[i][j] = take_s1 or take_s2

        return dp[0][0]

Example:
   s1 = "ab"
   s2 = "cd"
   s3 = "acbd"

DP Definition:
   dp(i, j) represents whether s3[i+j:] can be formed using s1[i:] and s2[j:].

DP Table:
             c      d
            j=0    j=1    j=2
  a   i=0   True   False  False
  b   i=1   True   True   False
      i=2   False  True   True

Explanation:

  State	| Remaining s3	| Remaining s1 |	Remaining s2 |	Result
 --------+--------------+--------------+---------------+--------
  (0,0)	|    acbd      |    ab        |	cd	          |  TRUE
  (0,1)	|    cbd	      |    ab        |	d	          |  FALSE
  (0,2)	|    bd	      |    ab        |	""	          |  FALSE
  (1,0)	|    cbd	      |    b         |	cd	          |  TRUE
  (1,1)	|    bd	      |    b         |	d	          |  TRUE
  (1,2)	|    d	      |    b         |	""	          |  FALSE
  (2,0)	|    bd	      |    ""        |	cd	          |  FALSE
  (2,1)	|    d	      |    ""        |	d	          |  TRUE
  (2,2)	|    ""	      |    ""        |	""	          |  TRUE

The key correction:
- dp(0,1) is False because "cbd" cannot be formed from "ab" and "d".
- dp(1,1) is False because "bd" cannot be formed from "b" and "d" in the required order.

######################################################################################################################################################################
3. Bottom-Up DP (Tabulation)

We will now solve the same problem iteratively.

DP state definition (NOTE THEY HAVE CHANGED DP DEFINTION)

Let:
   dp[i][j]
Represent whether the first i characters of s1 and the first j characters of s2 can form the first i + j characters of s3.

For example:
   dp[2][3]

   Means:
   Can we form the first 5 characters of s3 using:
   - First 2 characters of s1.
   - First 3 characters of s2.

### DP dimensions

   If:
      m = len(s1)
      n = len(s2)

   We need:
      dp = [[False] * (n + 1) for _ in range(m + 1)]

   Why m + 1 and n + 1?
      Because we need to represent the state where zero characters have been consumed as well as the states where all characters have been consumed.

### Base case

   Initially:
      dp[0][0] = True
   This means we can form an empty string using zero characters from both strings.

### Transitions

For every state dp[i][j], we have two possibilities.

Choice 1: Take the character from s1

   We can reach dp[i][j] from dp[i - 1][j].

   Conditions:
      i > 0
      s1[i - 1] == s3[i + j - 1]
      dp[i - 1][j] == True

   If all conditions are satisfied:
      dp[i][j] = True

   Why i - 1?
   Because dp[i][j] represents the first i characters of s1.
   The character we are currently adding is therefore:
      s1[i - 1]


Choice 2: Take the character from s2

   We can reach dp[i][j] from dp[i][j - 1].

   Conditions:
      j > 0
      s2[j - 1] == s3[i + j - 1]
      dp[i][j - 1] == True

   If all conditions are satisfied:
      dp[i][j] = True


### Final recurrence

Combining both choices:
   dp[i][j] =
         (dp[i - 1][j] and s1[i - 1] = s3[i + j - 1])
                           or
         (dp[i][j - 1] and s2[j - 1] = s3[i + j - 1])
We only consider a choice when its corresponding index is valid.

### Python implementation

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1)
        n = len(s2)
        if m + n != len(s3):
            return False

        dp = [[False] * (n + 1) for _ in range(m + 1)]

        dp[0][0] = True

        for i in range(m + 1):
            for j in range(n + 1):
                if i > 0 and s1[i - 1] == s3[i + j - 1]:
                    dp[i][j] |= dp[i - 1][j]

                if j > 0 and s2[j - 1] == s3[i + j - 1]:
                    dp[i][j] |= dp[i][j - 1]

        return dp[m][n]


### Complexity analysis

Let:
   m = len(s1)
   n = len(s2)

Time Complexity: O(m * n)
   We visit every cell of the DP table exactly once.
   Each cell performs at most two constant-time operations.

Space Complexity: O(m * n)
   We maintain a 2D DP table of dimensions (m + 1) * (n + 1).


Top down solution with same DP definition

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False

        memo = {}
        def dfs(i, j):
            # Base case
            if i == 0 and j == 0:
                return True

            if (i, j) in memo:
                return memo[(i, j)]

            result = False
            # Take last character from s1
            if i > 0 and s1[i - 1] == s3[i + j - 1]:
                result = dfs(i - 1, j)

            # Take last character from s2
            if j > 0 and s2[j - 1] == s3[i + j - 1]:
                result = result or dfs(i, j - 1)

            memo[(i, j)] = result
            return result

        return dfs(m, n)



######################################################################################################################################################################
4. Follow-up: Can you solve it using O(min(m, n)) space?

Space optimized DP

Yes.

We can optimize the 2D DP solution to use a 1D array.

### Key observation

Look at the transitions:
   dp[i][j] = dp[i - 1][j] or dp[i][j - 1]

More precisely, each transition also requires the corresponding character comparison.

Notice that:
   - dp[i - 1][j] comes from the previous row.
   - dp[i][j - 1] comes from the current row.

When calculating a cell, we only need:

   1. The value directly above it.
   2. The value immediately to its left.

We do not need the entire 2D table.

### How to convert it into 1D?

Instead of:
   dp = [[False] * (n + 1) for _ in range(m + 1)]


We use:
   dp = [False] * (n + 1)


Here:
   dp[j]

Represents the state for the current row and column j.

There is one important detail:

When iterating through columns from left to right:
- dp[j] still contains the previous row's value before we update it.
- dp[j - 1] already contains the current row's value.

Therefore:
   dp[j]       # Previous row, same column
   dp[j - 1]   # Current row, previous column
This allows us to calculate the new state without storing the complete table.

### Initialization

Initially:
   dp[0] = True
   This represents the empty prefixes.

### Transition

For every i and j:

Take from s1:
   dp[j] = dp[j] and s1[i - 1] == s3[i + j - 1]
This uses the previous row's value.

Take from s2:
   dp[j] = dp[j] or (
      dp[j - 1] and s2[j - 1] == s3[i + j - 1]
   )
This uses the current row's previous value.

We combine both possibilities using OR.

### Python implementation

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1)
        n = len(s2)
        if m + n != len(s3):
            return False

        # Keep the shorter string in s2.
        # This minimizes the DP array size.
        if n > m:
            s1, s2 = s2, s1
            m, n = n, m

        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(m + 1):
            for j in range(n + 1):

                k = i + j

                if i > 0:
                    dp[j] = ( dp[j] and s1[i - 1] == s3[k - 1] )

                if j > 0:
                    dp[j] = ( dp[j] or ( dp[j - 1] and s2[j - 1] == s3[k - 1] ) )

        return dp[n]


### Why do we swap s1 and s2?

The DP array has size:
   len(s2) + 1
We want s2 to be the shorter string.

Therefore, the space complexity becomes: O(min(m,n))

### Complexity analysis

| Complexity      | Value        |
| --------------- | ------------ |
| Time            | O(m * n)     |
| Auxiliary space | O(min(m, n)) |

We still visit every DP state, so time complexity remains unchanged.
However, instead of storing the entire 2D table, we store only one row.

## 5. Dry Run: Understanding the 1D DP

Consider:
   s1 = "ab"
   s2 = "cd"
   s3 = "acbd"

Initial state:
   dp = [True, False, False]

We have three columns because len(s2) + 1 = 3.

After processing i = 0:
   dp = [True, False, False]

After processing i = 1:
   dp = [True, True, False]

After processing i = 2:
   dp = [True, True, True]

Final answer:
   dp[2] == True

Therefore, s3 is a valid interleaving.

## 6. Comparison of all three approaches

| Approach        | Time     | Space        |
| --------------- | -------- | ------------ |
| Top-Down        | O(m × n) | O(m × n)     |
| Bottom-Up       | O(m × n) | O(m × n)     |
| Space Optimized | O(m × n) | O(min(m, n)) |

## 7. Important things to remember

1. The state (i, j) uniquely identifies how many characters we have consumed from both strings.
2. The current index in s3 is always i + j.
3. At every state, we have at most two choices: take from s1 or take from s2.
4. We use OR because either choice being successful is sufficient.
5. In bottom-up DP, we use the previous row and previous column.
6. In 1D DP, we overwrite the previous row while preserving the previous column's updated value.

'''

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False

        dp = [[False] * (n + 1) for _ in range(m + 1)]

        # Base case
        dp[m][n] = True

        # Fill from bottom-right to top-left
        for i in range(m, -1, -1):
            for j in range(n, -1, -1):

                if i == m and j == n:
                    continue

                k = i + j

                take_s1 = ( i < m and s1[i] == s3[k] and dp[i + 1][j] )
                take_s2 = ( j < n and s2[j] == s3[k] and dp[i][j + 1] )
                dp[i][j] = take_s1 or take_s2

        return dp[0][0]

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Examples from LeetCode
        ("ab", "cd", "acbd", True),
        ("aabcc", "dbbca", "aadbbcbcac", True),
        ("aabcc", "dbbca", "aadbbbaccc", False),
        ("", "", "", True),

        # Empty string edge cases
        ("abc", "", "abc", True),
        ("", "abc", "abc", True),
        ("abc", "", "abcd", False),
        ("", "abc", "ab", False),

        # Length mismatch
        ("abc", "def", "abcdefg", False),
        ("abc", "def", "abc", False),
        ("a", "b", "abc", False),

        # One string is completely consumed first
        ("abc", "def", "abcdef", True),
        ("abc", "def", "defabc", True),

        # Alternating characters
        ("aaa", "bbb", "ababab", True),
        ("aaa", "bbb", "aaabbb", True),
        ("aaa", "bbb", "bbbaaa", True),

        # Repeated characters and ambiguous choices
        ("aa", "ab", "aaba", True),
        ("aab", "axy", "aaxby", True),
        ("aab", "axy", "abaaxy", False),

        # Same characters but invalid ordering
        ("abc", "def", "adbcef", True),
        ("abc", "def", "abdecf", True),
        ("abc", "def", "acdbef", True),
        ("abc", "def", "abcfed", False),

        # Larger repeated-character cases
        ("aaaa", "aaaa", "aaaaaaaa", True),
        ("aaaa", "bbbb", "aaaabbbb", True),
        ("aaaa", "bbbb", "abababab", True),
        ("aaaa", "bbbb", "aaaabbbba", False),

        # Both strings contain overlapping characters
        ("abc", "abc", "aabbcc", True),
        ("abc", "abc", "abccba", False),
        ("aab", "aac", "aaabac", True),

        # Single-character cases
        ("a", "b", "ab", True),
        ("a", "b", "ba", True),
        ("a", "b", "aa", False),
        ("a", "", "a", True),
        ("", "b", "b", True),
    ]

    for i, (s1, s2, s3, expected) in enumerate(test_cases, 1):
        result = solution.isInterleave(s1, s2, s3)

        status = "PASS" if result == expected else "FAIL"

        print(
            f"Test {i}: {status} | "
            f"s1={s1!r}, s2={s2!r}, s3={s3!r} | "
            f"Expected={expected}, Got={result}"
        )