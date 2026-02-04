"""
Exercise 1.3: Free Fall Problem
Calculate the time for a ball to hit the ground when dropped from a tower.

Physics formula for free fall (initial velocity = 0):
h = (1/2) * g * t^2

Solving for t:
t = sqrt(2 * h / g)

where:
- h is the height (meters)
- g is gravitational acceleration (9.81 m/s^2)
- t is time (seconds)
"""

import math


def calculate_fall_time(height):
    """
    Calculate the time for a ball to fall from a given height.
    
    Args:
        height: Height in meters
        
    Returns:
        Time in seconds
    """
    g = 9.81  # gravitational acceleration in m/s^2
    
    if height < 0:
        raise ValueError("Height must be non-negative")
    
    time = math.sqrt(2 * height / g)
    return time


def main():
    """Main function to get user input and calculate fall time."""
    print("=" * 60)
    print("Exercise 1.3: Free Fall Time Calculator")
    print("=" * 60)
    print("\nThis program calculates the time for a ball to hit the ground")
    print("when dropped from a tower (ignoring air resistance).")
    
    # Calculate for the required example: 100m tower
    print("\n" + "-" * 60)
    print("Required calculation: Ball dropped from 100m tower")
    print("-" * 60)
    
    height_example = 100  # meters
    time_example = calculate_fall_time(height_example)
    
    print(f"Height: {height_example} m")
    print(f"Time to hit ground: {time_example:.4f} seconds")
    print(f"Time to hit ground: {time_example:.2f} seconds (rounded)")
    
    # Allow user to test with their own heights
    print("\n" + "-" * 60)
    print("Calculate for your own height:")
    print("-" * 60)
    
    while True:
        try:
            user_input = input("\nEnter tower height in meters [or 'q' to quit]: ")
            
            if user_input.lower() == 'q':
                break
            
            height = float(user_input)
            
            if height < 0:
                print("Height must be non-negative. Please try again.")
                continue
            
            time = calculate_fall_time(height)
            
            print(f"\nResults:")
            print(f"  Height: {height} m")
            print(f"  Time to hit ground: {time:.4f} seconds")
            
            # Additional information
            final_velocity = 9.81 * time
            print(f"  Final velocity: {final_velocity:.2f} m/s ({final_velocity * 3.6:.2f} km/h)")
            
        except ValueError as e:
            print(f"Invalid input: {e}. Please enter a valid number.")


if __name__ == "__main__":
    main()

