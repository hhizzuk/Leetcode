# Find the Green Ball

**Difficulty:** Medium  
**Topics:** Binary Search, Arrays, Objects

## Problem Description

You are given a list of `Ball` objects containing balls of different colors. Exactly one ball in the list is green. All other balls have different colors.

Your task is to find the green ball using **Binary Search**.

You are provided with a helper function:

```python
def is_green_ball(ball1: Ball, ball2: Ball) -> bool:
    pass
```

This function checks whether the green ball exists within a specified range of the list.

- `ball1` represents the starting index (inclusive).
- `ball2` represents the ending index (exclusive).

For example:

```python
is_green_ball(balls[0], balls[1])
```

Checks the range `[0, 1)`, which includes index `0` but excludes index `1`.

The function returns `True` if the green ball exists within that range and `False` otherwise.

## Your Task

Implement:

```python
def find_green_ball(balls: list[Ball]) -> Ball:
    pass
```

Use the provided `is_green_ball()` helper function and binary search to find and return the green ball.

## Examples

**Example 1:**

```python
Input: ["blue", "blue", "green", "red", "red"]

Output: Ball("green")
```

**Example 2:**

```python
Input: ["blue", "green", "red"]

Output: Ball("green")
```

**Example 3:**

```python
Input: ["green"]

Output: Ball("green")
```

## Constraints

- `1 <= len(balls)`
- Exactly one ball in the list is green.
- All other balls have different colors from green.
- You must use binary search.
- You may only use the provided helper function to check whether a range contains the green ball.

## Expected Complexity

- **Time Complexity:** O(log n)
- **Space Complexity:** O(1)

## Follow-up

Can you find the green ball without checking every element individually?

How can you use the helper function to eliminate half of the remaining search space at each step?