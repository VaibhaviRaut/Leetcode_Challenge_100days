
# 541. Reverse String II

class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        arr = list(s)
        n = len(arr)

        for start in range(0, n , 2*k):
            left = start
            right = min(start+k-1,n-1)

            while left <= right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1

        return "".join(arr)

# Solution: 
# Think of the string as a line of people.

# Let's say:

# s = "abcdefg"
# k = 2


# People are standing in a line:

# a b c d e f g


# The rule says:

# For every group of 2k people (here 2k = 4), turn around only the first k people.

# So with k = 2, every 4-person block looks like:

# [a b] [c d]


# Reverse only the first bracket.

# First Block
# a b c d


# Reverse only:

# a b


# Result:

# b a c d


# Entire string becomes:

# b a c d e f g


# or

# bacdefg

# Move to the Next 2k Block

# We jump 4 positions because we've already processed one complete 2k block.

# b a c d | e f g
#           ^
#         start here


# Remaining part:

# e f g


# Again reverse only first k=2 characters:

# e f -> f e


# Result:

# f e g


# Final string:

# b a c d f e g


# or

# bacdfeg

# Where do the two pointers come in?

# Suppose we want to reverse:

# a b


# Set:

# left = 0
# right = 1


# Swap:

# a b
# ↓ ↓
# b a


# Move inward:

# left += 1
# right -= 1


# Now:

# left = 1
# right = 0


# Stop because:

# left >= right


# The reverse is done.

# Example with Larger k
# s = "abcdefghijkl"
# k = 3


# Rule:

# reverse 3
# keep 3
# reverse 3
# keep 3


# Visual:

# [a b c] [d e f] [g h i] [j k l]


# Reverse first group:

# c b a d e f g h i j k l


# Now jump 2k = 6 positions.

# Next block starts at g:

# c b a d e f [g h i] [j k l]


# Reverse:

# c b a d e f i h g j k l


# Answer:

# cbadefihgjkl

# What does this line mean?
# for start in range(0, n, 2 * k):


# It's saying:

# Start at index 0, then jump by 2k every time.

# For:

# s = "abcdefghijkl"
# k = 3


# Indices:

# 0 1 2 3 4 5 6 7 8 9 10 11
# a b c d e f g h i j  k  l


# Loop values:

# start = 0
# start = 6


# because:

# 2*k = 6


# So we process:

# abc def
# ghi jkl


# one block at a time.

# Why do we use min()?

# Consider:

# s = "abcdefg"
# k = 4


# We want to reverse first 4 chars:

# a b c d


# Normally:

# right = start + k - 1


# gives:

# right = 3


# Fine.

# But later:

# start = 8


# or near the end of the string, there may be fewer than k characters remaining.

# For safety:

# right = min(start + k - 1, n - 1)


# This says:

# "Don't go beyond the last character of the string."

# The whole idea in one sentence

# Walk through the string in chunks of 2k, and for each chunk use two pointers to reverse only the first k characters.



# Problem Statement: 
# Given a string s and an integer k, reverse the first k characters for every 2k characters counting from the start of the string.

# If there are fewer than k characters left, reverse all of them. If there are less than 2k but greater than or equal to k characters, then reverse the first k characters and leave the other as original.

 

# Example 1:

# Input: s = "abcdefg", k = 2
# Output: "bacdfeg"
# Example 2:

# Input: s = "abcd", k = 2
# Output: "bacd"
 

# Constraints:

# 1 <= s.length <= 104
# s consists of only lowercase English letters.
# 1 <= k <= 104



