# PROGRAM:         Leap Year Checker
# PURPOSE:         Determines whether a given year is a leap year or not.
# INPUT:           The user is prompted to enter a year (integer).
# PROCESS:         The program checks if the entered year is a leap year using the leap year rules.
# OUTPUT:          Displays whether the entered year is a leap year or not.
# HONOR CODE:      On my honor, as an Aggie, I have neither given nor received unauthorized
#                  aid on this academic work.

import calendar

def is_leap_year(year):
    return calendar.isleap(year)
#Simple test
def test_is_leap_year():
    assert is_leap_year(2000) == True
    assert is_leap_year(1900) == False
    assert is_leap_year(2004) == True
    assert is_leap_year(2001) == False
    print("All tests passed.")

def main():
    year = int(input("Enter a year: "))
    if is_leap_year(year):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")

if __name__ == "__main__":
    main()
