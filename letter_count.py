# PROGRAM:         Letter Counter
# PURPOSE:         Counts the number of letters in a given text.
# INPUT:           The user is prompted to enter a text.
# PROCESS:         The program counts the number of letters in the text.
# OUTPUT:          Displays the number of letters in the text.
# HONOR CODE:      On my honor, as an Aggie, I have neither given nor received unauthorized
#                  aid on this academic work.

import string

def count_letters(text):
    return len(text)

def main():
    text = input("Enter a text: ")
    print(f"The number of letters in the text is {count_letters(text)}.")

# Simple test
def test_count_letters():
    assert count_letters("hello") == 5
    assert count_letters("") == 0
    assert count_letters("abc def") == 7
    assert count_letters("12345") == 5
    print("All tests passed.")


if __name__ == "__main__":
    main()