# 383. Ransom Note

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        
        freq = {}

        for char in magazine: 
            if char in freq:
                freq[char] += 1
            else: 
                freq[char] = 1
        
        for char in ransomNote:
            if char not in freq or freq[char]==0:
                return False
            
            freq[char] -= 1

        return True

# Solution: 

# We use the dictionary to count the frequency of words in the magazine word. 
# Then we check if the character is present in the frequency dictionary. && We check if the count for that char in the dict is not 0 because then that means before the for loop is complete, we are missing a char that means we cannot create the RansomNote form the magazine. 
# If the loop ends and we found all chars we basically can and therefore return True. 


# Problem Statement
# Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

# Each letter in magazine can only be used once in ransomNote.

 

# Example 1:

# Input: ransomNote = "a", magazine = "b"
# Output: false
# Example 2:

# Input: ransomNote = "aa", magazine = "ab"
# Output: false
# Example 3:

# Input: ransomNote = "aa", magazine = "aab"
# Output: true
 

# Constraints:

# 1 <= ransomNote.length, magazine.length <= 105
# ransomNote and magazine consist of lowercase English letters.



