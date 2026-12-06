'''
### Time Complexity: O(1)

This solution always receives exactly 4 cards, so the amount of work has a fixed maximum. In Big-O notation, that is O(1).

Why it can still try many possibilities:

* With 4 values (nCr = 4C2 = 6), it chooses 1 pair from 6 possible pairs and tries up to 6 results for each pair.
* With 3 values left (nCr = 3C2 = 3), it chooses 1 pair from 3 possible pairs and tries up to 6 results for each pair.
* With 2 values left (nCr = 2C2 = 1), it chooses the only pair and tries up to 6 results for each pair.

So the largest possible search is about `(6 × 6) × (3 × 6) × (1 × 6) = 3,888` paths. This number does not grow because the input is always 4 cards.

### If the input had `n` cards

At a level with `n` values, the algorithm can choose `n(n - 1) / 2` pairs. For each pair, it tries at most 6 results (`+`, `*`, two `-` directions, and two `/` directions).

The recurrence is:

`T(n) = 6 × [n(n - 1) / 2] × T(n - 1)`
      = 3n (n − 1) * T(n - 1)

    Now expand (unroll) it:
    T(n)     = 3n(n - 1) × T(n - 1)
             = 3n(n - 1) × 3(n - 1)(n - 2) × T(n - 2)
             = 3n(n - 1) × 3(n - 1)(n - 2) × ... × 3(2)(1) × T(1)

    There are `n - 1` recursive levels, so the `3` appears `n - 1` times:       3^(n - 1)

    The remaining factors form two factorials:
        n × (n - 1) × ... × 2 = n!
        (n - 1) × (n - 2) × ... × 1 = (n - 1)!

    Therefore:
        T(n) = 3^(n - 1) × n! × (n - 1)!

So the generalized running time is O(3^(n - 1) × n! × (n - 1)!). In plain language: the time grows extremely quickly as more cards are added. It is not O(n).

### Space Complexity: O(1)

The recursion depth is at most 3: each recursive call combines two values into one, reducing the number of values from 4 to 3, then 2, then 1.
Each call also creates small temporary lists (`rest` and `ops`). Since there are never more than 4 cards, both the recursion stack and these lists stay bounded by a fixed size. Therefore, the extra space used is O(1).

### Space for `n` cards

* Recursion stack only: O(n), because each call reduces the number of values by one.
* This exact implementation's total extra space: O(n²), because the `rest` lists from active recursive calls coexist. Their sizes can add up to `n + (n - 1) + ... + 1`.

    Using the arithmetic-series formula:        1 + 2 + 3 + ... + n = n(n + 1) / 2

    So:
        n + (n - 1) + ... + 1
        = n(n + 1) / 2
        = (n² + n) / 2

    For Big-O, we keep only the fastest-growing term and ignore constants:    (n² + n) / 2  →  O(n²)

    Example with 4 cards:                       4 + 3 + 2 + 1 = 10
    With 100 cards:                             100 + 99 + ... + 1 = 100 × 101 / 2 = 5,050

    So the memory grows roughly proportionally to `n²`.

Therefore, write O(n) when referring only to recursion depth, and O(n²) when referring to all auxiliary memory used by this implementation.

'''
class Solution:
    def judgePoint24(self, cards: list[int]) -> bool:
        if len(cards) == 1:
            EPS = 1e-6
            return abs(cards[0] - 24.0) < EPS

        for i in range(len(cards)):
            for j in range(i + 1, len(cards)):
                x = cards[i]
                y = cards[j]

                # operations
                ops = []
                ops.append(x + y)
                ops.append(x * y)
                ops.append(x - y)
                ops.append(y - x)

                if y != 0:
                    ops.append(x / y)
                if x != 0:
                    ops.append(y / x)

                # build rest list
                rest = []
                for k in range(len(cards)):
                    if k != i and k != j:
                        rest.append(cards[k])

                # try adding each result
                for val in ops:
                    rest.append(val)
                    if self.judgePoint24(rest):  # IMPORTANT: if any path True, stop early
                        return True
                    rest.pop()

        # if nothing worked
        return False


# Paste this below your Solution class (which must implement judgePoint24(self, cards: List[int]) -> bool)
if __name__ == "__main__":
    from typing import List

    solution = Solution()

    # test cases (diverse + edge cases) and their expected outputs
    tests: List[List[int]] = [
        [4, 1, 8, 7],  # example 1 (given) -> True
        [1, 2, 1, 2],  # example 2 (given) -> False
        [1, 1, 1, 1],  # all ones -> False
        [1, 3, 4, 6],  # classic solvable case -> True (6 / (1 - 3/4) = 24)
        [2, 2, 2, 2],  # all twos -> False
        [3, 3, 8, 8],  # tricky but solvable -> True
        [5, 2, 7, 8],  # solvable -> True
        [9, 1, 1, 1],  # typically not solvable -> False
        # Order-invariance checks (same numbers different order)
        [8, 7, 4, 1],  # permutation of example 1 -> True
        [6, 1, 3, 4],  # permutation of [1,3,4,6] -> True
    ]

    # expected answers for the tests above (as booleans)
    expected = [
        True,  # [4,1,8,7]
        False,  # [1,2,1,2]
        False,  # [1,1,1,1]
        True,  # [1,3,4,6]
        False,  # [2,2,2,2]
        True,  # [3,3,8,8]
        True,  # [5,2,7,8]
        False,  # [9,1,1,1]
        True,  # [8,7,4,1]
        True,  # [6,1,3,4]
    ]

    # run tests and print results
    all_passed = True
    for i, case in enumerate(tests):
        try:
            result = solution.judgePoint24(case)
        except Exception as e:
            print(f"Test {i + 1}: input={case} -> RAISED EXCEPTION: {e!r}")
            all_passed = False
            continue

        ok = (result == expected[i])
        status = "PASS" if ok else "FAIL"
        print(f"Test {i + 1}: input={case}, expected={expected[i]}, got={result} -> {status}")
        if not ok:
            all_passed = False

    if all_passed:
        print("\nAll tests passed (actual results matched expected values).")
    else:
        print("\nSome tests failed — check the outputs above and debug accordingly.")
