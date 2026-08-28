class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s)-1
        

        lowered_s = s.lower()

        while i < j: 
            if not self.isalpha(lowered_s[i]):
                i += 1
                continue
            
            if not self.isalpha(lowered_s[j]):
                j -= 1
                continue

            if lowered_s[i] != lowered_s[j]:
                return False

            i +=1 
            j -=1
        
        return True

    def isalpha(self,c: str) -> bool: 
        code = ord(c)
   
        if code >= 97 and code <= 122:
            return True

        if code >= 48 and code <= 57:
            return True

        return False