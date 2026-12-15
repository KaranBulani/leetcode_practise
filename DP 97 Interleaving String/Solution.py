'''
######################################################################################################################################################################
'''

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        # Examples from LeetCode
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