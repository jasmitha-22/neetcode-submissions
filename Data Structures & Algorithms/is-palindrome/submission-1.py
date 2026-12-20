class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = []
        for char in s:
            if char.isalnum():
                cleaned.append(char.lower())

        for i in range (len(cleaned)//2):
            if(cleaned[i] != cleaned[len(cleaned)-1-i]):
                return False
        return True