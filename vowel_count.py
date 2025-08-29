# PROGRAM:         Vowel Counter
# PURPOSE:         Counts the number of vowels in a given text.
# INPUT:           The user is prompted to enter a text.
# PROCESS:         The program counts the number of vowels in the text.
# OUTPUT:          Displays the number of vowels in the text.
# HONOR CODE:      On my honor, as an Aggie, I have neither given nor received unauthorized
#                  aid on this academic work.

import string

def count_vowels(text):
    return sum(1 for char in text if char.lower() in "aeiou")
#Simple test
def test_count_vowels():
    assert count_vowels("hello") == 2
    assert count_vowels("xyz") == 0
    assert count_vowels("AEIOU") == 5
    assert count_vowels("The quick brown fox") == 5
    print("All tests passed.")

def main():
    text = input("Enter a text: ")
    print(f"The number of vowels in the text is {count_vowels(text)}.")

if __name__ == "__main__":
    main()