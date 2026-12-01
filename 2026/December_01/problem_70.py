
# 70. Climbing Stairs

class Solution:
    def climbStairs(self, n: int) -> int:
        # ways (n) = ways(n - 1) + ways(n - 2)

        a = 1
        b = 2

        if n == 1:
            return 1

        for i in range(3, n + 1):
            a,b = b, (a + b)

        return b




# Solution Idea: 
# Example: n = 4


# Ahhh, I think I understand where you're getting stuck! You're imagining yourself starting at the bottom and asking:

# "How many different ways can I reach stair 4?"

# And your brain is trying to visualise all the routes from the START to stair 4 directly.

# That's perfectly reasonable! Let's approach it differently.

# Forget the formula for a moment. Let's physically stand on stair 4.
# 1. Imagine you're already standing at stair 4
# You don't need to think about how you got there from the beginning.

# Just ask yourself:

# What was my LAST move before reaching stair 4?

# You have only two choices:
# Two ways to make your final move
# Option 1
# Your last move was a 1-step jump.

# If you took one step to reach stair 4, where must you have been standing immediately before that?
# Stair 3 → Stair 4
# You must have been at stair 3!

# So every possible way of reaching stair 3 can become a way of reaching stair 4 by adding one final step.


# Option 2
# Your last move was a 2-step jump.

# If you jumped two steps to reach stair 4, where must you have been standing immediately before that?
# Stair 2 → Stair 4
# You must have been at stair 2!

# So every possible way of reaching stair 2 can become a way of reaching stair 4 by adding one final two-step jump.


# THAT is why we look at stairs 2 and 3!

# We aren't trying to calculate how to reach stair 2 or 3 for their own sake.

# We're using them as the two possible starting points for our FINAL move into stair 4.
# 2. Now let's draw the actual routes
# Suppose we have four stairs.

# There are 5 possible routes:
# All 5 ways to reach stair 4
# Route 1
# From stair 3: final move +1
# 1

# +
# 1

# +
# 1

# +
# 1




# Route 2
# From stair 3: final move +1
# 1

# +
# 1

# +
# 2




# Route 3
# From stair 2: final move +2
# 1

# +
# 2

# +
# 1




# Route 4
# From stair 3: final move +1
# 2

# +
# 1

# +
# 1




# Route 5
# From stair 2: final move +2
# 2

# +
# 2




# Now let's separate those five routes according to their LAST move.

# Routes ending in a 1-step move:
# - 1 + 1 + 1 + 1
# - 1 + 1 + 2
# - 2 + 1 + 1
# There are 3 routes.

# These all came from stair 3.

# Routes ending in a 2-step move:
# - 1 + 2 + 1? No, this route ends in 1, so it belongs to the first group.
# - 2 + 2
# There is only 1 route ending in a 2-step move? Let's check carefully: the complete list ending in 2 is:
# - 1 + 1 + 2
# - 2 + 2
# And the routes ending in 1 are:
# - 1 + 1 + 1 + 1
# - 1 + 2 + 1
# - 2 + 1 + 1
# So we have:
# - 3 routes from stair 3.
# - 2 routes from stair 2.
# Total = 3 + 2 = 5.
# \[
# ways(4)=ways(3)+ways(2)
# \]

# 5 total ways
# 3. Here's the mental trick I want you to use
# Whenever you encounter this problem, don't ask:

# "How do I get from the beginning to stair 4?"

# Instead, ask:

# "If I'm already at stair 4, what was the last move I made?"

# That question makes the problem much easier.





# Problem Statement:
# You are climbing a staircase. It takes n steps to reach the top.

# Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

 

# Example 1:

# Input: n = 2
# Output: 2
# Explanation: There are two ways to climb to the top.
# 1. 1 step + 1 step
# 2. 2 steps
# Example 2:

# Input: n = 3
# Output: 3
# Explanation: There are three ways to climb to the top.
# 1. 1 step + 1 step + 1 step
# 2. 1 step + 2 steps
# 3. 2 steps + 1 step
 

# Constraints:

1 <= n <= 45

