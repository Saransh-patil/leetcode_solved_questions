class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}

        sorted_vowels=sorted(char for char in s if char in vowels)

        index=0
        result=list(s)
        for i in range(0,len(s)):
            if result[i] in vowels:
                result[i]=sorted_vowels[index]
                index+=1
        
        return "".join(result)
