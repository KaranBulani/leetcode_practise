'''
The best approach is Dynamic Programming + Trie.
Since you're practicing recursion, memoization and DP, let's first understand the recursive solution and then optimize it using a Trie.

######################################################################################################################################################################
1. Understand the problem

Given:
s = "leetscode"
dictionary = ["leet", "code", "leetcode"]

We need to split the string into dictionary words while minimizing the number of unused characters.

One optimal split:

leet | s | code
       ↑
     extra

Answer = 1.

######################################################################################################################################################################
2. Recursive intuition

Think about processing the string from left to right.

At every index i, we have two choices:
1. Consider the current character as an extra character.
2. Find a dictionary word starting at index i and skip the entire word.

We want the minimum extra characters among all possible choices.

Define:
 dfs(i) = minimum extra characters from index i

### Base case

If we have processed the entire string:      dfs(n) = 0

### Choice 1: Current character is extra

    We consume one character.
    ans = 1 + dfs(i+1)

### Choice 2: A dictionary word starts at index i

    Suppose s[i:j] is a dictionary word.
    We can skip that entire word: ans = min(ans, dfs(j))
    Take the minimum across all possibilities.

######################################################################################################################################################################
3. Recursive solution with memoization

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        words = set(dictionary)
        n = len(s)
        memo = {}

        def dfs(i):
            if i == n:
                return 0
            if i in memo:
                return memo[i]

            # Choice 1: Current character is extra
            ans = 1 + dfs(i + 1)

            # Choice 2: Find dictionary words starting at i
            for j in range(i + 1, n + 1):
                if s[i:j] in words:
                    ans = min(ans, dfs(j))

            memo[i] = ans
            return ans

        return dfs(0)

s = "abx"
dictionary = ["a", "ab"]


dfs(0)
│
├── Choice 1: a is extra
│   │
│   └── 1 + dfs(1)
│       │
│       └── dfs(1)
│           │
│           ├── Choice 1: b is extra
│           │   │
│           │   └── 1 + dfs(2)
│           │       │
│           │       └── dfs(2)
│           │           │
│           │           └── 1 + dfs(3)
│           │               │
│           │               └── dfs(3) = 0
│           │
│           └── No dictionary word starting with b
│
└── Choice 2: Find words starting at a
    │
    ├── Found word: a
    │   │
    │   └── dfs(1)
    │
    └── Found word: ab
        │
        └── dfs(2)
            │
            └── Choice 1: x is extra
                │
                └── 1 + dfs(3)

dfs(2) = 1
dfs(1) = 2
dfs(0) = min(2, 2, 1) = 1

#######################################################################################################################################################################
Complexity

Let:
- N = length of string
- L = maximum dictionary word length

1. Number of recursive states:
   There are N + 1 possible states (dfs(0) to dfs(N)).
   Due to memoization, each state is computed only once.
   Complexity: O(N)

2. Number of substrings checked per state:
   dfs(0) checks N substrings.
   dfs(1) checks N-1 substrings.
   ...
   dfs(N-1) checks 1 substring.

   Total iterations = N + (N-1) + ... + 1
                    = N(N+1)/2
                    = O(N²)

3. Cost of creating a substring
    Creating a substring of length K costs O(K).
    Across all iterations, the total substring creation
    cost is O(N³).


    For example, in dfs(0):

    Substring	Creation cost
    a	            O(1)
    ab	            O(2)
    abc	            O(3)
    abcd	        O(4)
    abcde	        O(5)
    abcdef	        O(6)

    Total cost for dfs(0): O(1+2+3+4+5+6) = O(N^2)

    More precisely, the total substring creation cost is:
    SUM(i=0 to N-1) SUM(j=i+1 to N) O(j - i) = O(N^3)

4. Total time complexity:
   O(N) + O(N²) + O(N³)
   = O(N³)

Worst-case time complexity: approximately O(N^3).

Space complexity: O(N) for memoization, excluding substring and dictionary storage.
We can optimize this using a Trie.

######################################################################################################################################################################
4. Optimize using Trie

Why Trie?

In the previous solution, for every index i, we generate substrings:
    s[i:j]

For example, if:

s = "leetscode"

Starting at index 0, we check:
    l
    le
    lee
    leet
    leets
    leetsc
    ...

Instead, we can traverse a Trie character by character.
This allows us to identify dictionary words without repeatedly creating substrings.

### Step 1: Build the Trie

    For dictionary:
    ["leet", "code", "leetcode"]

    The Trie represents:
        Trie structure (simplified)
                                root
            l → e → e → t                  c → o → d → e
            End of word                    End of word

    The word "leetcode" shares the initial leet path and continues with code.

    Each Trie node contains:
    - children: mapping of characters to child nodes.
    - isEndOfWord: whether a dictionary word ends at this node.

### Step 2: DP + Trie

We retain the same DP definition:

 dfs(i) = minimum extra characters from index i

At every index:
1. Assume the current character is extra.
2. Start from the Trie root.
3. Traverse the string from index i.
4. Whenever we reach a node marked isEndOfWord, we found a dictionary word.
5. Consider skipping that word.

######################################################################################################################################################################
5. Optimized solution

class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEndOfWord = False

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        # Build Trie
        root = TrieNode()
        for word in dictionary:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.isEndOfWord = True

        n = len(s)
        memo = {}
        def dfs(i):
            if i == n:
                return 0
            if i in memo:
                return memo[i]

            # Choice 1: Current character is extra
            ans = 1 + dfs(i + 1)

            # Choice 2: Find dictionary words using Trie
            curr = root
            for j in range(i, n):
                if s[j] not in curr.children:
                    break
                curr = curr.children[s[j]]
                if curr.isEndOfWord:
                    ans = min(ans, dfs(j + 1))

            memo[i] = ans
            return ans
        return dfs(0)

######################################################################################################################################################################
7. Complexity analysis

Let:

- N = length of s
- D = total number of characters across dictionary words
- L = maximum dictionary word length

| Operation                | Complexity   |
| ------------------------ | ------------ |
| Build Trie               | O(D)         |
| Number of DP states      | O(N)         |
| Trie traversal per state | O(L)         |
| Total time               | O(N × L + D) |
| Space                    | O(N + D)     |

######################################################################################################################################################################
8. Important DP takeaway

Notice something interesting.

We haven't changed the DP state at all.

It is still:
dfs(i) = minimum extra characters from index i

We only optimized how we identify dictionary words.

The DP handles the optimization problem. The Trie optimizes word searching.
This distinction is important: sometimes an algorithm can be improved without changing its DP recurrence.

######################################################################################################################################################################
1. Bottom-up DP — Without Trie

### DP definition (NOTE DP DEFINITION IS CHANGED)
 dp[i] = minimum extra characters in s[0:i]

Here, dp[i] represents the minimum extra characters in the first i characters.

Initialization:
    dp = [0] * (n + 1)

Initially, we assume all characters are extra:
    dp[i] = i

Why? If we don't find any dictionary words, all i characters are extra.

### Transitions

At every position i, we have two choices.

Choice 1: Current character is extra

    If we have already processed i characters, then:
    dp[i+1] = min(dp[i+1], dp[i]+1)

Choice 2: A dictionary word ends at the current position

    Suppose s[j:i+1] is a dictionary word.
    Then we can use the previous optimal result and skip the entire word:
    dp[i+1] = min(dp[i+1], dp[j])

######################################################################################################################################################################
Python solution

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        words = set(dictionary)
        n = len(s)

        dp = [0] * (n + 1)
        for i in range(n + 1):
            dp[i] = i

        # instead of above we can also do:
        # dp = [float("inf")] * (n + 1)
        # dp[0] = 0

        for i in range(n):

            # Choice 1: Current character is extra
            dp[i + 1] = min(dp[i + 1], dp[i] + 1)

            # Choice 2: Find dictionary words ending at i
            for j in range(i + 1):
                if s[j:i + 1] in words:
                    dp[i + 1] = min(dp[i + 1], dp[j])

        return dp[n]

Complexity

Let N be the length of s.
- Time: O(N^3) worst case due to substring creation and hashing.
- Space: O(N + D), where D is dictionary storage.

######################################################################################################################################################################
2. Bottom-up DP — With Trie (Optimized)

We will use the same DP definition:
 dp[i] = minimum extra characters in s[0:i]

The difference is that instead of checking every possible substring using a set, we traverse the Trie.

######################################################################################################################################################################
Transition

At each index i, we start searching for words from that position.

Choice 1: Current character is extra
 dp[i+1] = min(dp[i+1], dp[i]+1)

Choice 2: Find dictionary words starting at i

Suppose Trie traversal identifies a dictionary word ending at index j.
Then:
 dp[j+1] = min(dp[j+1], dp[i])

Notice the difference:
- Without Trie: We look backwards for words ending at the current index.
- With Trie: We look forwards for words starting at the current index.

Both approaches are valid.

######################################################################################################################################################################
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEndOfWord = False

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        # Build Trie
        root = TrieNode()
        for word in dictionary:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.isEndOfWord = True

        n = len(s)
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(n):

            # Choice 1: Current character is extra
            dp[i + 1] = min(dp[i + 1], dp[i] + 1)

            # Choice 2: Find dictionary words starting at i
            curr = root
            for j in range(i, n):
                if s[j] not in curr.children:
                    break
                curr = curr.children[s[j]]
                if curr.isEndOfWord:
                    dp[j + 1] = min(dp[j + 1], dp[i])

        return dp[n]

######################################################################################################################################################################
Complexity

Let:
- N = length of string.
- D = total characters across dictionary words.
- L = maximum dictionary word length.

| Operation      | Complexity   |
| -------------- | ------------ |
| Build Trie     | O(D)         |
| DP transitions | O(N × L)     |
| Total time     | O(D + N × L) |
| Space          | O(D + N)     |

######################################################################################################################################################################
3. Compare both approaches

| Feature              | Without Trie    | With Trie      |
| -------------------- | --------------- | -------------- |
| DP type              | Bottom-up       | Bottom-up      |
| DP state             | dp[i]           | dp[i]          |
| Word searching       | Set + substring | Trie traversal |
| Search direction     | Backward        | Forward        |
| Time                 | O(N³)           | O(D + N × L)   |
| Extra data structure | Set             | Trie           |

######################################################################################################################################################################
4. Dry run of the Trie approach

Input:
s = "leetscode"
dictionary = ["leet", "code", "leetcode"]

We start with:
dp = [0, inf, inf, inf, inf, inf, inf, inf, inf, inf]

The DP transitions are:
| i | Action      | Updated DP            |
| - | ----------- | --------------------- |
| 0 | Find leet   | dp[4] = 0             |
| 1 | Extra e     | dp[2] = 1             |
| 2 | Extra e     | dp[3] = 2             |
| 3 | Extra t     | dp[4] = 1 (already 0) |
| 4 | Extra s     | dp[5] = 1             |
| 4 | Find code   | dp[9] = 1             |
| 5 | Extra c     | dp[6] = 2             |
| 6 | Extra o     | dp[7] = 3             |
| 7 | Extra d     | dp[8] = 4             |

Final:
 dp[9] = 1
Answer = 1

######################################################################################################################################################################
5. Important observation for your DP practice

Both solutions are doing exactly the same optimization.
Think about the difference in the transitions:

Without Trie:

for i in range(n):
    for j in range(i + 1):
        if s[j:i+1] in words:
            dp[i+1] = min(dp[i+1], dp[j])

With Trie:

for i in range(n):
    curr = root

    for j in range(i, n):
        if s[j] not in curr.children:
            break
        curr = curr.children[s[j]]
        if curr.isEndOfWord:
            dp[j+1] = min(dp[j+1], dp[i])

The key lesson: DP determines how to optimize the answer; the data structure determines how efficiently you discover valid transitions.
This is a useful pattern in more advanced DP problems: optimize the transition search without changing the underlying DP state.

######################################################################################################################################################################
Let's identify exactly what work gets repeated in recursion and how memoization/DP eliminates it.

1. Start with the recursive definition

We defined:
 dfs(i) = minimum extra characters from index i

At every index, we have two choices:
1. Mark the current character as extra and move to i + 1.
2. Find a dictionary word starting at i and jump to the index after that word.

Consider:
s = "leetscode"
dictionary = ["leet", "code"]


######################################################################################################################################################################
2. Where does repeated work happen?

Let's visualize the recursive calls.

Recursion tree (simplified)

                 dfs(0)
                   |
          ┌────────┴────────┐
        Extra 1          Word leet
          |                  |
        dfs(1)             dfs(4)
          |
        dfs(2)
          |
        dfs(3)
          |
        dfs(4)

dfs(4) is reached through two different paths!

Let's understand those paths.

Path 1: Treat characters as extra

plaintext
dfs(0)
  → dfs(1)
    → dfs(2)
      → dfs(3)
        → dfs(4)


Path 2: Recognize leet as a dictionary word

plaintext
dfs(0)
  → dfs(4)

Both paths reach dfs(4).

But what does dfs(4) represent?

dfs(4) = minimum extra characters in "scode"

The remaining problem is exactly the same, regardless of how we reached index 4.

This is the repeated work that makes DP possible.


'''
from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEndOfWord = False

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:

        # Build Trie
        root = TrieNode()
        for word in dictionary:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.isEndOfWord = True

        n = len(s)
        memo = {}
        def dfs(i):
            if i == n:
                return 0
            if i in memo:
                return memo[i]

            # Choice 1: Current character is extra
            ans = 1 + dfs(i + 1)

            # Choice 2: Find dictionary words using Trie
            curr = root
            for j in range(i, n):
                if s[j] not in curr.children:
                    break
                curr = curr.children[s[j]]
                if curr.isEndOfWord:
                    ans = min(ans, dfs(j + 1))

            memo[i] = ans
            return ans
        return dfs(0)

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Original examples
        ("apple", ["app", "le"], 0),
        ("leetscode", ["leet", "code", "leetcode"], 1),
        ("sayhelloworld", ["hello", "world"], 3),

        # Entire string is present
        ("leetcode", ["leetcode"], 0),
        ("apple", ["apple", "app", "ple"], 0),

        # No dictionary word matches
        ("abcdef", ["xyz", "pqr"], 6),

        # Single character
        ("a", ["a"], 0),
        ("a", ["b"], 1),

        # Single character dictionary words
        ("abcde", ["a", "b", "c", "d", "e"], 0),
        ("abcde", ["a", "c", "e"], 2),

        # Overlapping / alternative word matches
        ("abcd", ["ab", "bc", "cd"], 2),
        ("aaaaa", ["a", "aa", "aaa"], 0),
        ("abcdef", ["abc", "def", "abcd"], 0),

        # Extra characters between valid words
        ("leetxyzcode", ["leet", "code"], 3),
        ("helloworld", ["hello", "world"], 0),
        ("xhelloyworldz", ["hello", "world"], 2),

        # Prefix and suffix matches
        ("applepie", ["apple"], 3),
        ("pieapple", ["apple"], 3),

        # Multiple possible segmentations
        ("catsanddog", ["cat", "cats", "and", "sand", "dog"], 0),
        ("aaaaab", ["a", "aa", "aaa"], 1),

        # Dictionary words longer than input
        ("abc", ["abcd", "abcde"], 3),

        # Repeated patterns
        ("abcabcabc", ["abc", "ab", "bc"], 0),
        ("abababab", ["ab", "aba", "bab"], 0),
    ]

    for i, (s, dictionary, expected) in enumerate(test_cases, 1):
        result = solution.minExtraChar(s, dictionary)

        status = "PASS" if result == expected else "FAIL"

        print(f"Test {i}: {status}")
        print(f"  s          = {s}")
        print(f"  dictionary = {dictionary}")
        print(f"  Expected   = {expected}")
        print(f"  Got        = {result}")
        print("-" * 60)