class Solution:
    def isPalindrome(self, s: str) -> bool:
        L,R = 0, len(s) - 1

        while L < R:
            if s[L].isalnum() == False or s[L] == ' ':
                L+=1
            elif s[R].isalnum() == False or s[L] == ' ':
                R-=1
            elif s[R].lower() == s[L].lower():
                L += 1 
                R-= 1 
            else:
                return False
        return True