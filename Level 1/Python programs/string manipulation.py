sentence = input("Enter a sentence: ")
print("Uppercase:", sentence.upper())
vowels = "aeiouAEIOU"
count = sum(1 for ch in sentence if ch in vowels)
print("Number of vowels:", count)
print("Reversed Sentence:", sentence[::-1])