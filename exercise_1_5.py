"""
Exercise 1.5: Function Minimization
Find the minimum value of f(x, y) = x^2 + xy + y^2 on the interval x, y in [-10, 10].

The program evaluates the function at grid points (m*h, k*h) where m, k are integers
and h is the step size.
"""


def f(x, y):
    """
    Evaluate the function f(x, y) = x^2 + xy + y^2.
    
    Args:
        x: x-coordinate
        y: y-coordinate
        
    Returns:
        Function value at (x, y)
    """
    return x**2 + x*y + y**2


def find_minimum(x_min, x_max, y_min, y_max, step):
    """
    Find the minimum value of the function on a grid.
    
    Args:
        x_min: Minimum x value
        x_max: Maximum x value
        y_min: Minimum y value
        y_max: Maximum y value
        step: Step size for grid
        
    Returns:
        Tuple of (min_value, min_x, min_y)
    """
    min_value = float('inf')
    min_x = None
    min_y = None
    
    # Generate grid points
    x = x_min
    while x <= x_max:
        y = y_min
        while y <= y_max:
            value = f(x, y)
            if value < min_value:
                min_value = value
                min_x = x
                min_y = y
            y += step
        x += step
    
    return min_value, min_x, min_y


def main():
    """Main function for function minimization."""
    print("=" * 70)
    print("Exercise 1.5: Function Minimization")
    print("=" * 70)
    print("\nFind minimum of f(x, y) = x^2 + xy + y^2 on [-10, 10] x [-10, 10]")
    
    # Get step size from user
    while True:
        try:
            step = float(input("\nEnter step size h (e.g., 0.1, 0.01, 0.001): "))
            if step <= 0:
                print("Step size must be positive. Please try again.")
                continue
            if step > 1:
                print("Warning: Large step size may miss the minimum.")
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    print(f"\nSearching with step size h = {step}...")
    print("This may take a moment for small step sizes...")
    
    # Find minimum
    x_min, x_max = -10, 10
    y_min, y_max = -10, 10
    
    min_value, min_x, min_y = find_minimum(x_min, x_max, y_min, y_max, step)
    
    # Calculate number of grid points evaluated
    num_points_x = int((x_max - x_min) / step) + 1
    num_points_y = int((y_max - y_min) / step) + 1
    total_points = num_points_x * num_points_y
    
    print("\n" + "-" * 70)
    print("Results:")
    print("-" * 70)
    print(f"Minimum value: f({min_x}, {min_y}) = {min_value}")
    print(f"Location: x = {min_x}, y = {min_y}")
    print(f"Grid points evaluated: {total_points:,} ({num_points_x} x {num_points_y})")
    
    # Analytical solution for comparison
    print("\n" + "-" * 70)
    print("Analytical solution:")
    print("-" * 70)
    print("The function f(x, y) = x^2 + xy + y^2 can be analyzed using calculus.")
    print("Taking partial derivatives and setting them to zero:")
    print("  df/dx = 2x + y = 0")
    print("  df/dy = x + 2y = 0")
    print("Solving this system: x = 0, y = 0")
    print("Therefore, the true minimum is f(0, 0) = 0")
    print(f"\nYour numerical result: f({min_x}, {min_y}) = {min_value}")
    print(f"Error: {abs(min_value - 0)}")
    
    # Verify it's a minimum by checking the Hessian
    print("\nVerification: The Hessian matrix at (0, 0) is:")
    print("  H = [[2, 1],")
    print("       [1, 2]]")
    print("Eigenvalues: 1 and 3 (both positive)")
    print("Therefore, (0, 0) is indeed a minimum.")
    
    # Show some nearby values
    print("\n" + "-" * 70)
    print("Function values at some points:")
    print("-" * 70)
    test_points = [(0, 0), (1, 0), (0, 1), (1, 1), (-1, -1), (2, -1)]
    for x, y in test_points:
        print(f"  f({x:3}, {y:3}) = {f(x, y):6.2f}")


if __name__ == "__main__":
    main()

