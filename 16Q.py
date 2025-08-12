def count_vowels_consonants(s):
    vowels = set("aeiouAEIOU")
    vowel_count = 0
    consonant_count = 0
    
    for ch in s:
        if ch.isalpha():  # Only count letters
            if ch in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    return vowel_count, consonant_count

# Input
s = input()
v, c = count_vowels_consonants(s)
print(v, c)
