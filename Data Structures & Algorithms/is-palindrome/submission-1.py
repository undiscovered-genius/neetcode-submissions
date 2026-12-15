class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(ch for ch in s if ch.isalnum())
        l = len(s)
        # print(s,l, l%2)
        if l%2 == 0:
            # print('in')
            # print(l, int(l/2), s[:int(l/2)].lower(), int(l/2), s[int(l/2):].lower()[::-1])
            if s[:int(l/2)].lower() == s[int(l/2):].lower()[::-1]:
                return True
            return False
        else:
            # print('out')
            # print(l,int(l/2), s[:int(l/2)].lower(), int(l/2)+1, s[int(l/2)+1:].lower()[::-1])
            if s[:int(l/2)].lower() == s[int(l/2)+1:].lower()[::-1]:
                return True
            return False