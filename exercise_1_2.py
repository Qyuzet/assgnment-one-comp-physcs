"""
Exercise 1.2: Greatest Common Divisor (GCD)
Implement Euclid's algorithm using recursion to calculate GCD.

Euclid's formula:
g(m,n) = m,              if n = 0
g(m,n) = g(n, m mod n),  if n > 0
"""

def gcd(m, n):
    """
    Calculate the greatest common divisor of m and n using Euclid's algorithm.
    
    Args:
        m: First non-negative integer
        n: Second non-negative integer
        
    Returns:
        Greatest common divisor of m and n
    """
    if n == 0:
        return m
    else:
        return gcd(n, m % n)


def main():
    """Main function to demonstrate GCD calculation."""
    print("=" * 60)
    print("Exercise 1.2: Greatest Common Divisor (Euclid's Algorithm)")
    print("=" * 60)
    
    # Calculate GCD of 108 and 192 as required
    m, n = 108, 192
    result = gcd(m, n)
    
    print(f"\nCalculating GCD of {m} and {n}:")
    print(f"GCD({m}, {n}) = {result}")
    
    # Show the recursive steps for educational purposes
    print("\nRecursive steps:")
    print(f"  GCD(108, 192)")
    print(f"  = GCD(192, 108)      [since 192 mod 108 = 84, wait...]")
    print(f"  = GCD(192, 108)")
    print(f"  = GCD(108, 84)       [192 mod 108 = 84]")
    print(f"  = GCD(84, 24)        [108 mod 84 = 24]")
    print(f"  = GCD(24, 12)        [84 mod 24 = 12]")
    print(f"  = GCD(12, 0)         [24 mod 12 = 0]")
    print(f"  = 12")
    
    # Allow user to test with their own numbers
    print("\n" + "-" * 60)
    print("Test with your own numbers:")
    print("-" * 60)
    
    while True:
        try:
            user_m = int(input("\nEnter first number (m) [or -1 to exit]: "))
            if user_m == -1:
                break
            user_n = int(input("Enter second number (n): "))
            
            if user_m < 0 or user_n < 0:
                print("Please enter non-negative integers.")
                continue
            
            user_result = gcd(user_m, user_n)
            print(f"GCD({user_m}, {user_n}) = {user_result}")
            
        except ValueError:
            print("Invalid input. Please enter integers.")
        except RecursionError:
            print("Numbers too large for recursion depth.")


if __name__ == "__main__":
    main()

