"""
Main runner for all Computational Physics exercises.
Week 1 - Python Programming Exercises
"""

import sys


def print_menu():
    """Display the exercise menu."""
    print("\n" + "=" * 70)
    print("COMPUTATIONAL PHYSICS - WEEK 1 EXERCISES")
    print("=" * 70)
    print("\n1. Exercise 1.1: Prime Number Checker")
    print("   Find 100 prime numbers after a given number n")
    print("\n2. Exercise 1.2: Greatest Common Divisor (GCD)")
    print("   Calculate GCD using Euclid's recursive algorithm")
    print("\n3. Exercise 1.3: Free Fall Problem")
    print("   Calculate time for a ball to fall from a tower")
    print("\n4. Exercise 1.4: Basketball Projectile Motion")
    print("   Analyze basketball shot trajectory")
    print("\n5. Exercise 1.5: Function Minimization")
    print("   Find minimum of f(x,y) = x^2 + xy + y^2")
    print("\n6. Exercise 1.6: Density Calculator")
    print("   Calculate density and identify material")
    print("\n0. Exit")
    print("=" * 70)


def run_exercise(choice):
    """Run the selected exercise."""
    exercises = {
        '1': 'exercise_1_1',
        '2': 'exercise_1_2',
        '3': 'exercise_1_3',
        '4': 'exercise_1_4',
        '5': 'exercise_1_5',
        '6': 'exercise_1_6'
    }
    
    if choice in exercises:
        module_name = exercises[choice]
        try:
            module = __import__(module_name)
            print("\n" + "=" * 70)
            print(f"Running {module_name}.py")
            print("=" * 70)
            module.main()
            return True
        except ImportError as e:
            print(f"\nError: Could not import {module_name}.py")
            print(f"Details: {e}")
            return False
        except Exception as e:
            print(f"\nError running exercise: {e}")
            return False
    else:
        print("\nInvalid choice. Please try again.")
        return False


def main():
    """Main function to run the exercise menu."""
    print("\n" + "=" * 70)
    print("WELCOME TO COMPUTATIONAL PHYSICS EXERCISES")
    print("SCIE6063001 - Week 1: Python Programming")
    print("=" * 70)
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (0-6): ").strip()
        
        if choice == '0':
            print("\nThank you for using the exercise program!")
            print("=" * 70)
            sys.exit(0)
        
        run_exercise(choice)
        
        input("\n\nPress Enter to return to menu...")


if __name__ == "__main__":
    main()

