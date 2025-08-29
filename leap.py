"""
PROGRAM:  Leap Year Checker
PURPOSE:  Determines whether a given year is a leap year or not.
INPUT:    The user is prompted to enter a year (integer).
PROCESS:  The program checks if the entered year is a leap year using the leap year rules.
OUTPUT:   Displays whether the entered year is a leap year or not.
HONOR CODE: On my honor, as an Aggie, I have neither given nor received unauthorized
            aid on this academic work.
"""

from calendar import isleap


def is_leap_year(year: int) -> bool:
    """Return True if the given year is a leap year, else False."""
    return isleap(year)


def test_is_leap_year() -> None:
    assert is_leap_year(2000)
    assert not is_leap_year(1900)
    assert is_leap_year(2004)
    assert not is_leap_year(2001)
    print("All tests passed.")


def main() -> None:
    try:
        year_str = input("Enter a year: ").strip()
        year = int(year_str)
    except ValueError:
        print("Please enter a valid integer year.")
        return

    print(f"{year} is{' ' if is_leap_year(year) else ' not '}a leap year.")


if __name__ == "__main__":
    main()
