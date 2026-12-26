class Solution:
    def isPalindrome(self, s: str) -> bool:
        def alphaNum(c: str) -> bool:
            return (
                (ord('A') <= ord(c) <= ord('Z'))
                or (ord('a') <= ord(c) <= ord('z'))
                or (ord('0') <= ord(c) <= ord('9'))
            )

        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not alphaNum(s[l]):
                l += 1
            while r > l and not alphaNum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l, r = l + 1, r - 1

        return True

        # using two pointers, left and right pointer
        # we'll use ascii values to determine whether the char is alpha numeric 
        # use a while loop ( while not alphanumeric keep incremeting left and decremet right)
      
            

        
        