"""
Exercise 1.1: Prime Number Checker
Write a function that checks if a number is prime and print out 100 prime numbers 
after some given number n.
"""

def is_prime(num):
    """
    Check if a number is prime.
    
    Args:
        num: Integer to check
        
    Returns:
        Boolean indicating if the number is prime
    """
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(num)
    i = 3
    while i * i <= num:
        if num % i == 0:
            return False
        i += 2
    
    return True


def print_100_primes_after(n):
    """
    Print 100 prime numbers after a given number n.
    
    Args:
        n: Starting number (exclusive)
    """
    count = 0
    current = n + 1
    primes = []
    
    while count < 100:
        if is_prime(current):
            primes.append(current)
            count += 1
        current += 1
    
    print(f"\n100 prime numbers after {n}:")
    print("-" * 60)
    
    # Print in rows of 10 for better readability
    for i in range(0, 100, 10):
        print(" ".join(f"{p:6d}" for p in primes[i:i+10]))
    
    print("-" * 60)
    print(f"First prime: {primes[0]}")
    print(f"Last prime: {primes[-1]}")


def main():
    """Main function to get user input and execute the program."""
    print("=" * 60)
    print("Exercise 1.1: Prime Number Checker")
    print("=" * 60)
    
    while True:
        try:
            n = int(input("\nEnter a number n to find 100 primes after it: "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    print_100_primes_after(n)


if __name__ == "__main__":
    main()

