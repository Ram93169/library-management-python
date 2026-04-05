# Write a function to count vowels in a string.
def count_vowels(word):
    count=0
    for ch in word:
        if ch in "aeiou":
            count+=1
    print(count)

count_vowels("SunniPundai")