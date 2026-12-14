# Arithmetic and Geometric Progressions

## Arithmetic Progression (AP)

An arithmetic progression is a sequence where the difference between consecutive terms is constant.

Example: `3, 7, 11, 15, ...`

- First term: `a = 3`
- Common difference: `d = 7 - 3 = 4`

### Formulas

**nth term**

```text
a_n = a + (n - 1)d
```

**sum of the first n terms**

```text
S_n = n / 2 × [2a + (n - 1)d]
```

If the last term `l` is known:

```text
S_n = n / 2 × (a + l)
```

### Worked example

For `3, 7, 11, 15, ...`, find the 10th term and the sum of the first 10 terms.

```text
a_10 = 3 + (10 - 1) × 4 = 39

S_10 = 10 / 2 × [2 × 3 + (10 - 1) × 4]
     = 5 × 42
     = 210
```

## Geometric Progression (GP)

A geometric progression is a sequence where each term is obtained by multiplying the previous term by a constant ratio.

Example: `2, 6, 18, 54, ...`

- First term: `a = 2`
- Common ratio: `r = 6 / 2 = 3`

### Formulas

**nth term**

```text
a_n = a × r^(n - 1)
```

**sum of the first n terms**, when `r ≠ 1`

```text
S_n = a × (r^n - 1) / (r - 1)
```

Equivalent form:

```text
S_n = a × (1 - r^n) / (1 - r)
```

**infinite sum**, valid only when `|r| < 1`

```text
S_infinity = a / (1 - r)
```

### Worked example

For `2, 6, 18, 54, ...`, find the 5th term and the sum of the first 5 terms.

```text
a_5 = 2 × 3^(5 - 1) = 2 × 81 = 162

S_5 = 2 × (3^5 - 1) / (3 - 1)
    = 2 × 242 / 2
    = 242
```

## Quick comparison

| Feature | AP | GP |
| --- | --- | --- |
| Change between terms | Add/subtract a fixed value | Multiply/divide by a fixed value |
| Constant | Common difference `d` | Common ratio `r` |
| nth term | `a + (n - 1)d` | `a × r^(n - 1)` |
