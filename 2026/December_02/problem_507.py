# 507. Perfect Number


class Solution:
    def checkPerfectNumber(self, num: int) -> bool:

        if num <= 1:
            return False
        
        res = 1
        i = 2

        while i * i <= num:
            if num % i == 0:
                res += i

                if i != num // i:
                    res += num // i
            i += 1

        return True if num == res else False



# Solution:
# Range from 1 to sqrt of the num 
# If 28 % 2 == 0, then you know that 2 and 14 are both divisors.

# You don't need to separately search for 14.

# That's the observation we can use to optimise your solution.

# Once you reach √28 (approximately 5.29), you've found all the pairs.

# Why?

# Because after the square root, the divisor pairs simply start repeating in reverse order.

# For example:
# - 2 gives us 14.
# - 4 gives us 7.
# - 7 would give us 4 again.
# - 14 would give us 2 again.
# So we only need to check up to the square root of the number.



# Problem Statement: 
# A perfect number is a positive integer that is equal to the sum of its positive divisors, excluding the number itself. A divisor of an integer x is an integer that can divide x evenly.

# Given an integer n, return true if n is a perfect number, otherwise return false.

 

# Example 1:

# Input: num = 28
# Output: true
# Explanation: 28 = 1 + 2 + 4 + 7 + 14
# 1, 2, 4, 7, and 14 are all divisors of 28.
# Example 2:

# Input: num = 7
# Output: false
 

# Constraints:

# 1 <= num <= 108

