"""
Exercise 1.4: Basketball Projectile Motion
Determine if a basketball shot scores and find the optimal angle.

Projectile motion formulas:
x(t) = v0 * cos(theta) * t
y(t) = y0 + v0 * sin(theta) * t - (1/2) * g * t^2

where:
- v0 is initial velocity (m/s)
- theta is launch angle (radians)
- y0 is initial height (m)
- g is gravitational acceleration (9.81 m/s^2)
"""

import math


def calculate_trajectory(v0, angle_deg, y0, distance):
    """
    Calculate if the ball goes through the hoop.
    
    Args:
        v0: Initial velocity (m/s)
        angle_deg: Launch angle (degrees)
        y0: Initial height (m)
        distance: Horizontal distance to hoop (m)
        
    Returns:
        Height of ball at the given distance
    """
    g = 9.81  # m/s^2
    angle_rad = math.radians(angle_deg)
    
    # Time to reach horizontal distance
    t = distance / (v0 * math.cos(angle_rad))
    
    # Height at that time
    y = y0 + v0 * math.sin(angle_rad) * t - 0.5 * g * t * t
    
    return y


def check_score(v0, angle_deg, y0, hoop_distance, hoop_height, tolerance=0.15):
    """
    Check if the shot scores.
    
    Args:
        v0: Initial velocity (m/s)
        angle_deg: Launch angle (degrees)
        y0: Initial height (m)
        hoop_distance: Distance to hoop (m)
        hoop_height: Height of hoop (m)
        tolerance: Acceptable height difference (m)
        
    Returns:
        Tuple of (scores: bool, ball_height: float)
    """
    ball_height = calculate_trajectory(v0, angle_deg, y0, hoop_distance)
    height_diff = abs(ball_height - hoop_height)
    scores = height_diff <= tolerance
    
    return scores, ball_height


def find_optimal_angle(v0, y0, hoop_distance, hoop_height, angle_min=20, angle_max=80, step=0.1):
    """
    Find the angle that makes the ball go through the hoop.
    
    Args:
        v0: Initial velocity (m/s)
        y0: Initial height (m)
        hoop_distance: Distance to hoop (m)
        hoop_height: Height of hoop (m)
        angle_min: Minimum angle to search (degrees)
        angle_max: Maximum angle to search (degrees)
        step: Step size for angle search (degrees)
        
    Returns:
        List of angles that result in a score
    """
    scoring_angles = []
    
    angle = angle_min
    while angle <= angle_max:
        scores, ball_height = check_score(v0, angle, y0, hoop_distance, hoop_height)
        if scores:
            scoring_angles.append((angle, ball_height))
        angle += step
    
    return scoring_angles


def main():
    """Main function for basketball shot analysis."""
    print("=" * 70)
    print("Exercise 1.4: Basketball Projectile Motion")
    print("=" * 70)
    
    # Given parameters
    v0 = 7.0  # m/s
    angle_given = 60.0  # degrees
    y0 = 2.2  # m (initial height)
    hoop_distance = 4.6  # m
    hoop_height = 3.05  # m
    
    print("\nGiven parameters:")
    print(f"  Initial velocity: {v0} m/s")
    print(f"  Launch angle: {angle_given} degrees")
    print(f"  Initial height: {y0} m")
    print(f"  Distance to hoop: {hoop_distance} m")
    print(f"  Hoop height: {hoop_height} m")
    
    # Part a) Check if the given shot scores
    print("\n" + "-" * 70)
    print("Part a) Does the player score with a 60-degree shot?")
    print("-" * 70)
    
    scores, ball_height = check_score(v0, angle_given, y0, hoop_distance, hoop_height)
    
    print(f"\nBall height at hoop distance: {ball_height:.3f} m")
    print(f"Hoop height: {hoop_height} m")
    print(f"Difference: {ball_height - hoop_height:.3f} m")
    print(f"\nResult: {'SCORES!' if scores else 'MISSES!'}")
    
    # Part b) Find the optimal angle
    print("\n" + "-" * 70)
    print("Part b) Finding optimal angles for scoring")
    print("-" * 70)
    
    scoring_angles = find_optimal_angle(v0, y0, hoop_distance, hoop_height)
    
    if scoring_angles:
        print(f"\nFound {len(scoring_angles)} angle(s) that result in a score:")
        print("\nAngle (deg)  |  Ball Height (m)  |  Difference (m)")
        print("-" * 55)
        for angle, height in scoring_angles:
            diff = height - hoop_height
            print(f"  {angle:6.1f}     |     {height:.3f}        |     {diff:+.3f}")
        
        # Show the best angles (closest to hoop height)
        best_angles = sorted(scoring_angles, key=lambda x: abs(x[1] - hoop_height))[:3]
        print(f"\nBest angle(s) (closest to hoop height):")
        for angle, height in best_angles:
            print(f"  {angle:.1f} degrees (ball at {height:.3f} m)")
    else:
        print("\nNo scoring angles found with the given parameters.")
        print("The ball cannot reach the hoop with this velocity.")


if __name__ == "__main__":
    main()

