"""
Simple script to calculate 33 + 4 and print the result.
"""

def calculate_sum(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b


if __name__ == "__main__":
    a = 33
    b = 4
    result = calculate_sum(a, b)
    print(result)
