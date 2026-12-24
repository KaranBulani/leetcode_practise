## How to know DP is applicable here:

🧠 Why DP can be hard to spot

What you described:

> “I start trying combinations / alternatives and get stuck in brute force”

Trying choices is a good place to start. Dynamic programming (DP) describes a problem using **states** and **transitions**. A state is a short summary of progress so far. A transition is one step from one state to another. You can often find a DP solution by improving a recursive search. You can also build it directly with loops.

Memoization saves answers to states so recursion can reuse them. Tabulation fills in answers in the order they are needed. State compression stores the information in a state more compactly. You can use it with either method.

---
🔍 The mental trigger for DP

When you see a problem, ask:

❓ “Can I describe partial progress with a state, and derive its answer from smaller or earlier states?”

If yes, DP may fit. If recursion reaches the same state more than once, memoization can save work. You can also fill a set of states with a loop.

---
🧩 Step-by-step recognition framework

Use these questions:

---
1. Can I define the problem in terms of choices?

Example (House Robber):
* At index `i`, I have 2 choices:
  * rob → go to `i+2`
  * skip → go to `i+1`

👉 A sequence of choices is a good sign that DP may fit.

---
2. Does the problem ask for optimization?

Look for keywords:
* max / min / count / ways

👉 If you need the best, least, or number of ways, and have choices, DP may fit. A state should keep the past information needed to make future choices.

---
3. Can I write a recursive relation?

Try forcing yourself:
```
f(i) = best answer starting from index i
```

If you can express:
```
f(i) = max(
    nums[i] + f(i+2),
    f(i+1)
)
```
👉 This is a DP recurrence. With memoization, repeated calls to `f(i)` reuse the saved answer. Or, you can fill the answers in order with a loop.

---
4. Will recursion repeat work?

Draw a small recursion tree:

For House Robber:
```
f(0)
 ├── f(2)
 │    ├── f(4)
 │    └── f(3)
 └── f(1)
      ├── f(3)  <-- repeated!
      └── f(2)  <-- repeated!
```
👉 The repeated states show where memoization saves work. This is common in DP, but it is not required for every DP solution.

---
5. Can the state be represented more compactly?

Keep only the information needed to make future choices. If the state includes a set of items, a bitmask can store that set in one integer. For `n` items, bit `i` is `1` if item `i` is included. There are `2^n` possible masks.

For example, a traveling salesperson DP can use:

```text
dp[mask][last] = minimum cost to visit the items in mask and finish at last
```

`mask` stores which items have been visited. `last` stores the final item, which is needed for the next step. This is still DP: define the states, how they lead to other states, and the answer for each state. The bitmask is just a compact way to store part of a state.

“Compression” can also mean using less memory for the answers. If each row only uses the row before it, keep two rows instead of the whole table. If each value uses only the previous two values, keep two variables. A bitmask makes the state smaller; these methods make the answer storage smaller.

---
🚨 Moving beyond brute force

You’re doing this:
> “Try combinations”

This means you may be thinking in terms of:

👉 *subsets / permutations mindset*

Try switching to:

👉 *state transition mindset*

---
🔄 A different way to think about it

❌ Brute force view

“Let me try all combinations of houses”

✅ DP view

“At each index, what’s the best I can do?”

---
🧠 A simple DP template

When you get stuck, try this:
```
1. Define state:
   f(i) = answer starting from i

2. Define choices:
   take / not take

3. Write recurrence:
   f(i) = best of choices

4. Choose how to compute states: memoize on demand or tabulate in dependency order
5. If useful, encode the state compactly (for example, with a bitmask)
```

---
🧪 Quick DP check

Ask these questions:

| Question                            | If YES         |
| ----------------------------------- | -------------- |
| Is it optimization (max/min/count)? | → DP likely    |
| Do I have choices at each step?     | → DP likely    |
| Can I define a state like f(i)?     | → DP likely    |
| Does recursion reach the same state again? | → Memoization can save work |
| Is greedy failing?                  | → DP likely    |

---
⚡ Compare with other methods

Binary search, two pointers, and sliding windows usually have simpler, specialized solutions and do not need a DP table. But a problem does not stop being DP just because the solution has no recursion. Many DP solutions use loops.

---
🧠 A useful way to start

Start by identifying the state and how it changes. Recursion can help you find this, but it is not the only way.

1. Describe what information determines the remaining problem.
2. Write the choices/transitions and base cases.
3. Check whether states repeat. If they do, memoization may help. You can also build a table directly.

Repeated states are one clue for DP. A clear set of states and transitions is another.

---
🔥 Practice idea

For your next 10 problems:
* Write down the state and transitions first.
* Use recursion if it helps explain the choices. Then check whether states repeat.

Then ask:
> “What is the state, and what information does it need to retain?”

This helps you understand what the DP state needs to store.

---
🎯 Takeaway

Look for a useful state and a rule for computing its answer from other states. Use memoization when states repeat. Use compact encodings, such as bitmasks, when they make states easier to store.

---
## How to turn top-down DP into bottom-up DP

---
🧠 1. Identify the state

In top-down (memoization), you usually have:
```python
def dfs(i, ...):
    if base_case:
        return value
    if memo[i] exists:
        return memo[i]
    
    memo[i] = recurrence
    return memo[i]
```
👉 The function parameters usually tell you the **state**.

The state is the information needed to find the answer from this point onward. Some parameters may be unnecessary if they can be worked out from other parameters.

---
🧮 2. Write the recurrence

Example:

```python
dp[i] = max(dp[i-1], nums[i] + dp[i-2])
```

👉 This is the key step.

If you cannot write the recurrence, you are not ready to build the table.

---
📦 3. Choose the table shape

From parameters:

| Top-down param | Bottom-up table |
| -------------- | --------------- |
| `i`            | `dp[i]`         |
| `i, j`         | `dp[i][j]`      |
| `mask, last`   | `dp[mask][last]` |

The table does not need a separate dimension for every parameter. If a parameter is a set of chosen or visited items, a bitmask can store it compactly. For `n` items, bit `i` tells whether item `i` is included. There are `2^n` possible masks.

When choosing what to store, ask:

1. **How should I represent a state?** A bitmask may compactly encode a set or subset.
2. **How many state answers must I retain?** If only the previous row is needed, use two rows; if only the previous two values are needed, use two variables.

The first question is about storing the state. The second is about storing the answers. You can do both in one DP.

---
🚦 4. Set the base cases

Copy the recursive base cases into the table.

Example:

```python
if i == 0: return nums[0]
```

becomes:

```python
dp[0] = nums[0]
```

#### Common base case patterns

_Pattern 1: Counting Ways Problems_

In problems like:
* Combination Sum IV
* Coin Change II
* Target Sum

Here, `dp[i]` usually means:
> “number of ways to form amount i”

Then:
```python
dp[0] = 1
```

because there is one way to make amount `0`: choose nothing.

This lets the other amounts build from `0`.

Example:

If:
```python
dp[2] += dp[0]
```

that means the coin with value `2` makes amount `2` from amount `0`.

If `dp[0]` were `0`, no combinations could start from amount `0`.

_Pattern 2: Optimization Problems (min/max)_

In problems like:
* Coin Change (minimum coins)
* Perfect Squares
* Min Cost Climbing Stairs

Here, `dp[i]` can mean:
> minimum operations/cost/items needed to reach i

Then `dp[0]` is often:
```python
dp[0] = 0
```

because it takes zero coins to make amount `0`.

Example:

```python
dp[x] = min(dp[x], dp[x-coin] + 1)
```

If:

```python
x == coin
```

then:

```python
dp[coin] = dp[0] + 1 = 1
```

which is correct: one coin makes that amount.

_Pattern 3: Boolean Reachability Problems_

In problems like:

* Word Break
* Partition Equal Subset Sum
* Can Sum

Here, `dp[i]` means:

> “Can I reach state i?”

Then:

```python
dp[0] = True
```

because:

> the empty state is reachable by choosing nothing

_Unreachable states_

For a minimum-cost problem, use `float("inf")` for states that cannot be reached yet. For a maximum problem where some states may be impossible, use `-float("inf")`. This keeps an impossible state from looking like a real answer of `0`.

```python
dp = [float("inf")] * (target + 1)
dp[0] = 0
```


_Quick Mental Rule_

Before writing base case, ask:

> “What does dp[i] represent?”

Then plug in:

```text
What should dp[0] mean under that definition?
```

This helps you choose the right base case.

---
🔄 5. Choose the loop order

Compute each state before any state that depends on it.

Ask:
> "What does dp[i] depend on?"

Example:
* depends on `i-1`, `i-2`

👉 Loop forward.

```python
for i in range(2, n):
```

### Loop direction can change the result

In knapsack problems, loop direction controls whether the current item can be used again.

**Use each item at most once (0/1 knapsack):** loop capacity downward. This makes the update use answers from before this item was considered.

```python
for weight, value in items:
    for cap in range(capacity, weight - 1, -1):
        dp[cap] = max(dp[cap], dp[cap - weight] + value)
```

**Items can be reused (unbounded knapsack):** loop capacity upward. The update can use an answer that already includes this item.

```python
for weight, value in items:
    for cap in range(weight, capacity + 1):
        dp[cap] = max(dp[cap], dp[cap - weight] + value)
```

For counting, loop order can decide whether order matters. With coins, put the coin loop outside to count combinations. Put the amount loop outside to count ordered sequences (permutation).

```python
# Order does not matter: combinations
ways = [0] * (target + 1)
ways[0] = 1
for coin in coins:
    for amount in range(coin, target + 1):
        ways[amount] += ways[amount - coin]
```

```python
# Order matters: sequences / permutation
ways = [0] * (target + 1)
ways[0] = 1
for amount in range(1, target + 1):
    for coin in coins:
        if coin <= amount:
            ways[amount] += ways[amount - coin]
```

---
🧱 6. Fill the table

Turn the recursive calls into loop updates.

---
🔥 Example: House Robber 

🧠 Top-down

```python
def dfs(i):
    if i >= n:
        return 0
    
    if i in memo:
        return memo[i]
    
    rob = nums[i] + dfs(i+2)
    skip = dfs(i+1)
    
    memo[i] = max(rob, skip)
    return memo[i]
```
---
🔁 Convert to Bottom-up

Step 1: State

`dfs(i)` → `dp[i]`

---
Step 2: Meaning

`dp[i] = the most money we can get from index i to the end`

---
Step 3: Base case

```python
dp[n] = 0
dp[n+1] = 0
```
---
Step 4: Direction

`dp[i]` depends on `dp[i+1]` and `dp[i+2]`.

👉 So, loop **backwards**.

---
Step 5: Code

```python
n = len(nums)
dp = [0] * (n + 2)

for i in range(n - 1, -1, -1):
    rob = nums[i] + dp[i + 2]
    skip = dp[i + 1]
    dp[i] = max(rob, skip)

return dp[0]
```

---
⚡ Think:

✅ "What does dp[i] represent?"

Once the meaning is clear, it is easier to build the table.

---
🧩 Patterns You’ll See Often

1. Forward DP

```python
dp[i] depends on dp[i-1]
```

→ loop from `0` to `n`

---
2. Backward DP

```python
dp[i] depends on dp[i+1]
```

→ loop from `n-1` to `0`

---
3. 2D DP

```python
dp[i][j] depends on dp[i-1][j], dp[i][j-1]
```

→ use nested loops

---
4. Compressed-state DP

```text
dp[mask][last] = best answer for the subset encoded by mask, ending at last
```

→ add an item that is not in `mask`, then update the mask and endpoint. First define what the state means, then write its transitions and base cases. The bitmask is a compact way to store the subset.

---
5. Memory-compressed DP

If you only need part of the table, store only that part. For example, if a row uses the previous row, keep just `previous` and `current`. Check the update order: an in-place update can reuse a value too early.

---
6. Prefix sums for faster transitions

Sometimes `dp[i]` needs the sum of many earlier DP values. A prefix-sum array can answer a range sum quickly:

```python
range_sum = prefix[right + 1] - prefix[left]
```

This can make a transition faster when it adds a whole range of previous states. First write the direct recurrence; use prefix sums when you see repeated range-sum work.

---
7. Rebuild the choices

If the problem asks which items or steps make the answer, save which choice produced each best DP value. Start from the final state and follow those saved choices backward. The DP table gives the answer value; the saved choices give one way to reach it.

---
🚨 Common Mistakes

* ❌ Using the wrong loop direction
* ❌ Forgetting to set base cases
* ❌ Copying recursive code without defining what each table entry means
* ❌ Forgetting extra space when needed (`n+1`, `n+2`)

---
💡 Final Mental Model

To turn recursion into a bottom-up solution:
1. Turn the function's state into table indices.
2. Turn recursive calls into table lookups.
3. Store the returned answer in the table.
4. Choose a loop order that calculates needed states first.

In bottom-up DP, the loops calculate states in an order that follows their dependencies.

---
## Converting Recursion to Top-Down DP (Memoization)

---

### Why plain recursion can be slow

If different paths reach the same state, plain recursion solves that state more than once. Memoization saves the answer so later calls can reuse it.

For this problem, a recursive state is:
dfs(i, curr_target)

Here:
* `i` is the current index.
* `curr_target` is the amount still needed.

Without memoization, the same `(i, curr_target)` pair may be solved many times.

---

### Step-by-Step Conversion Process

---

#### Step 1: Identify the Recursive State

Find the values that change between recursive calls.

In this recursion:
```python
dfs(i + 1, curr_target - nums[i])
dfs(i + 1, curr_target + nums[i])
```

The changing values are:
* i
* curr_target

So the DP state is:
(i, curr_target)

---

#### Step 2: Return the answer from the function

_Original Approach_

The original recursion changes a global variable: `res += 1`.

This is harder to memoize.

_Approach that works well with DP_

Instead of changing a global variable, make the function return the number of ways.

Define `dfs(state)` to mean:

> “How many valid ways are there from this state?”

#### Step 3: Rewrite the Base Case

_Original Base Case_
```python
if i == len(nums) and curr_target == 0:
    res += 1
```

_DP Base Case_
```python
if i == len(nums):
    return 1 if curr_target == 0 else 0
```

This means:
* If all numbers are used and the remaining target is `0`, one valid expression was found.
* Otherwise, no valid expression was found.
---
#### Step 4: Return Recursive Answers

_Original Recursion_
```python
dfs(i+1, curr_target - nums[i])
dfs(i+1, curr_target + nums[i])
```

_DP Recursion_

Each recursive call returns a number of valid ways. Add the results:

```python
return (
    dfs(i+1, curr_target - nums[i]) +
    dfs(i+1, curr_target + nums[i])
)
```
---
#### Step 5: Add Memoization

Save each answer with its state as the key:
```python
memo[(i, curr_target)] = answer
```

Before solving a state, check whether its answer is saved:

```python
if (i, curr_target) in memo:
    return memo[(i, curr_target)]

```
This prevents solving the same state again.

---

#### Core Mindset Shift

_Plain recursion_
> “Change a shared result”

Uses: `res += 1`

_Top-down DP_

> “This function returns the answer for this state.”

Memoization can then save that answer for reuse.

---

#### General Recipe: Recursion → Top-Down DP

When turning recursion into DP:

1. Find the changing values. These form the state.
2. Make the function return an answer instead of changing a global variable.
3. Save answers in `memo[state]` so repeated states can reuse them.
---
