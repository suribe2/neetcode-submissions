class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        #create a sliding window of length k
        #loop over the string and count the max amount of vowels
        #hold the amount of vowels in the substring
        #compare max amount with current amount
        #return max amount

        vowel = {"a", "e", "i", "o", "u"}
        count = 0
        maxCount = 0
        l = 0

        for r in range(len(s)):
            count += 1 if s[r] in vowel else 0
            if r - l + 1 > k:
                count -= 1 if s[l] in vowel else 0
                l += 1
            maxCount = max(maxCount, count)
        return maxCount
            

        
        
