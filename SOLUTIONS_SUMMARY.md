# Solutions Summary - Week 1 Exercises

## Exercise 1.1: Prime Number Checker

**Implementation:** `exercise_1_1.py`

The program implements an efficient prime checking algorithm that:
- Tests divisibility only up to sqrt(n)
- Skips even numbers after checking for 2
- Prints 100 prime numbers after any user-specified number

**Example Output:**
For n = 10, the first few primes are: 11, 13, 17, 19, 23, 29, 31, 37, 41, 43...

## Exercise 1.2: Greatest Common Divisor

**Implementation:** `exercise_1_2.py`

**Required Calculation:** GCD(108, 192)

**Answer:** **12**

**Recursive Steps:**
```
GCD(108, 192)
= GCD(192, 108)
= GCD(108, 84)    [192 mod 108 = 84]
= GCD(84, 24)     [108 mod 84 = 24]
= GCD(24, 12)     [84 mod 24 = 12]
= GCD(12, 0)      [24 mod 12 = 0]
= 12
```

## Exercise 1.3: Free Fall Problem

**Implementation:** `exercise_1_3.py`

**Required Calculation:** Ball dropped from 100m tower

**Physics Formula:**
```
h = (1/2) * g * t²
t = sqrt(2 * h / g)
```

**Answer:** **4.52 seconds**

**Detailed Calculation:**
- Height: 100 m
- Gravitational acceleration: 9.81 m/s²
- Time: sqrt(2 * 100 / 9.81) = 4.5152 seconds
- Final velocity: 44.29 m/s (159.46 km/h)

## Exercise 1.4: Basketball Projectile Motion

**Implementation:** `exercise_1_4.py`

**Given Parameters:**
- Initial velocity: 7 m/s
- Launch angle: 60 degrees
- Initial height: 2.2 m
- Distance to hoop: 4.6 m
- Hoop height: 3.05 m

**Part a) Does the player score?**

**Answer:** **NO, the player MISSES**

**Calculation:**
- Ball height at hoop distance: 1.695 m
- Hoop height: 3.05 m
- Difference: -1.355 m (ball is too low)

**Part b) Find the optimal angle**

**Answer:** With the given velocity of 7 m/s, **no angle will result in a score**. The ball does not have sufficient velocity to reach the hoop at the correct height from the given distance.

**Analysis:**
The initial velocity is too low for the given distance and height requirements. To score, the player would need either:
- Higher initial velocity (>7 m/s), or
- Closer distance to the hoop, or
- Lower hoop height

## Exercise 1.5: Function Minimization

**Implementation:** `exercise_1_5.py`

**Function:** f(x, y) = x² + xy + y²

**Domain:** x, y ∈ [-10, 10]

**Numerical Answer:** Depends on step size h
- For h = 0.1: f(0, 0) = 0
- For h = 0.01: f(0, 0) = 0
- For h = 0.001: f(0, 0) = 0

**Analytical Solution:**
Taking partial derivatives:
```
∂f/∂x = 2x + y = 0
∂f/∂y = x + 2y = 0
```

Solving the system:
```
x = 0, y = 0
```

**Answer:** **Minimum value is 0 at point (0, 0)**

**Verification:**
The Hessian matrix at (0, 0):
```
H = [[2, 1],
     [1, 2]]
```
Eigenvalues: 1 and 3 (both positive) → confirms it's a minimum

## Exercise 1.6: Density Calculator

**Implementation:** `exercise_1_6.py`

**Given Data:**
- Mass: 858 g
- Volume: 40 cm³

**Calculation:**
```
Density = Mass / Volume
Density = 858 / 40 = 21.45 g/cm³
```

**Answer:** **PLATINUM**

**Material Identification:**
- Calculated density: 21.45 g/cm³
- Platinum density: 21.4 g/cm³
- Difference: 0.05 g/cm³

This is the closest match in the material table. The small difference (0.23%) is likely due to measurement uncertainty or impurities in the sample.

**Material Density Table (sorted):**
```
Material      Density (g/cm³)
lithium       0.534
ice           0.920
coal          1.1-1.4
magnesium     1.7
granite       2.6-2.7
aluminum      2.7
steel         7.8
iron          7.8
copper        8.3-9.0
lead          11.3
uranium       18.7
gold          19.3
platinum      21.4  <-- MATCH
osmium        22.6
iridium       22.6
```

## Summary of Key Results

1. **Exercise 1.1:** Prime checker implemented successfully
2. **Exercise 1.2:** GCD(108, 192) = **12**
3. **Exercise 1.3:** Fall time from 100m = **4.52 seconds**
4. **Exercise 1.4a:** Player **MISSES** with 60° shot
5. **Exercise 1.4b:** **No scoring angle** exists with 7 m/s velocity
6. **Exercise 1.5:** Minimum = **0** at **(0, 0)**
7. **Exercise 1.6:** Material is **PLATINUM** (density = 21.45 g/cm³)

