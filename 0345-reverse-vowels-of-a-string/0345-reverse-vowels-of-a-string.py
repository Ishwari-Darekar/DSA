class Solution(object):
    def reverseVowels(self, s):
        vowels = "aeiouAEIOU"
        s = list(s)

        arr = []

        for ch in s:
            if ch in vowels:
                arr.append(ch)                  # [vowels from s]

        for i in range(len(s)):
            if s[i] in vowels:
                s[i] = arr.pop()                # to replace the vowels in reverse order

        return "".join(s)                   


        