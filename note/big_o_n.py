# Understanding the constraint
# 1 <= s1.length, s2.length <= 10^4


# s1.length means the length of string s1 (number of characters).

# s2.length means the length of string s2.

# 1 <= s1.length → the string must have at least 1 character.

# s1.length <= 10^4 → the string can have at most 10,000 characters.

# ✅ Same goes for s2. So the strings are between 1 and 10,000 characters long.

# 2️⃣ Why it matters for time complexity

# When you decide how fast your solution must be, you look at the maximum input size:

# Here, s1 and s2 can each be 10⁴ characters max.

# That means any solution that loops over every character once will do at most:

# 10,000 (s1) + 10,000 (s2) = 20,000 operations → O(n) solution


# This is very safe.

# If you did nested loops, like comparing every character of s1 with every character of s2:

# 10,000 * 10,000 = 100,000,000 operations → O(n²)


# This is borderline okay (100 million ops) but could time out, depending on the platform.

# 3️⃣ How to identify the allowed complexity

# Step 1: Check max input size (n = 10^4 here).
# Step 2: Compare to table of safe complexities:

# Max n	Safe Complexity
# 10⁴	O(n), O(n log n) ✅
# 10⁴	O(n²) ⚠ maybe slow

# Step 3: Choose solution type:

# Sorting strings → O(n log n) → fine.

# Counting letters → O(n) → better.

# Nested loops → O(n²) → risky.

# So here, anything O(n log n) or O(n) is safe, because n ≤ 10⁴.


| Input size (n) | Allowed complexity | Approx operations | Notes / Examples                          |
| -------------- | ------------------ | ----------------- | ----------------------------------------- |
| n ≤ 10         | O(n!)              | ≤ 3,628,800       | Brute force permutations, factorial loops |
| n ≤ 20         | O(2ⁿ)              | ≤ 1,048,576       | Subset generation, recursive DP           |
| n ≤ 50         | O(n³)              | ≤ 125,000         | Triple nested loops                       |
| n ≤ 100        | O(n³)              | ≤ 1,000,000       | Triple nested loops just OK               |
| n ≤ 500        | O(n²)              | ≤ 250,000         | Double nested loops are fine              |
| n ≤ 1,000      | O(n²)              | ≤ 1,000,000       | Double loops OK                           |
| n ≤ 10,000     | O(n log n)         | ≈ 140,000         | Sorting, divide and conquer, fast DP      |
| n ≤ 100,000    | O(n log n)         | ≈ 2,000,000       | Efficient sorting, segment trees          |
| n ≤ 1,000,000  | O(n)               | 1,000,000         | Linear scan only                          |
| n ≤ 10⁷        | O(n)               | 10,000,000        | Very careful linear solution              |
| n > 10⁸        | O(1) or O(log n)   | —                 | Only very efficient methods               |
1️⃣ Why “smaller n allows slower algorithms”

The key is operations per second.

Computers can usually do about 10⁸ operations per second safely in coding problems.

So, the maximum number of operations your algorithm can do depends on n (input size) and the complexity of your algorithm.

2️⃣ Example: O(n²) for small n

Suppose n = 10:

O(n²) → 10 × 10 = 100 operations → tiny → very fast

O(n³) → 10 × 10 × 10 = 1,000 operations → still fast

Suppose n = 100:

O(n²) → 100 × 100 = 10,000 operations → fine

O(n³) → 100 × 100 × 100 = 1,000,000 → okay, maybe slightly slower but often acceptable

Suppose n = 10,000:

O(n²) → 10,000 × 10,000 = 100,000,000 → risky, might time out

O(n³) → 10,000³ = 1,000,000,000,000 → way too slow

✅ So the smaller n is, the more “expensive” algorithms (like O(n²) or O(n³)) are allowed because the total number of operations is still small.

3️⃣ The idea in short

Small input → slow algorithm can work

Medium input → need faster algorithm

Large input → must be very fast (linear or log-line