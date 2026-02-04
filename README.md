# Computational Physics - Week 1 Exercises

**Course:** SCIE6063001 - Computational Physics  
**Topic:** Python Programming Exercises

## Overview

This repository contains solutions to six computational physics exercises focusing on fundamental Python programming concepts and physics applications.

## Exercises

### Exercise 1.1: Prime Number Checker
**File:** `exercise_1_1.py`

Implements a function to check if a number is prime and prints 100 prime numbers after a user-specified number n.

**Key Concepts:**
- Prime number algorithm
- Efficient divisibility checking
- User input handling

**Usage:**
```bash
python exercise_1_1.py
```

### Exercise 1.2: Greatest Common Divisor (GCD)
**File:** `exercise_1_2.py`

Implements Euclid's algorithm using recursion to calculate the GCD of two numbers. Calculates GCD(108, 192) as required.

**Key Concepts:**
- Recursive algorithms
- Euclid's algorithm
- Modular arithmetic

**Formula:**
```
g(m,n) = m,              if n = 0
g(m,n) = g(n, m mod n),  if n > 0
```

**Usage:**
```bash
python exercise_1_2.py
```

### Exercise 1.3: Free Fall Problem
**File:** `exercise_1_3.py`

Calculates the time for a ball to hit the ground when dropped from a tower, ignoring air resistance.

**Key Concepts:**
- Kinematic equations
- Free fall motion
- Square root calculations

**Physics Formula:**
```
h = (1/2) * g * t^2
t = sqrt(2 * h / g)
```

**Usage:**
```bash
python exercise_1_3.py
```

### Exercise 1.4: Basketball Projectile Motion
**File:** `exercise_1_4.py`

Analyzes a basketball shot using projectile motion equations. Determines if a shot scores and finds optimal angles.

**Key Concepts:**
- Projectile motion
- Trajectory calculations
- Optimization

**Given Parameters:**
- Initial velocity: 7 m/s
- Launch angle: 60 degrees
- Initial height: 2.2 m
- Distance to hoop: 4.6 m
- Hoop height: 3.05 m

**Usage:**
```bash
python exercise_1_4.py
```

### Exercise 1.5: Function Minimization
**File:** `exercise_1_5.py`

Finds the minimum value of f(x, y) = x² + xy + y² on the interval [-10, 10] using grid search.

**Key Concepts:**
- Numerical optimization
- Grid search algorithms
- Function evaluation

**Usage:**
```bash
python exercise_1_5.py
```

### Exercise 1.6: Density Calculator
**File:** `exercise_1_6.py`

Calculates material density and identifies the material from a reference table. Determines the material of a cube weighing 858g with volume 40 cm³.

**Key Concepts:**
- Density calculations
- Material properties
- Closest match algorithms

**Usage:**
```bash
python exercise_1_6.py
```

## Running the Exercises

### Individual Exercises
Run any exercise directly:
```bash
python exercise_1_1.py
python exercise_1_2.py
python exercise_1_3.py
python exercise_1_4.py
python exercise_1_5.py
python exercise_1_6.py
```

### All Exercises (Menu System)
Use the main runner script for an interactive menu:
```bash
python run_all_exercises.py
```

## Requirements

- Python 3.6 or higher
- Standard library only (no external dependencies)

## File Structure

```
.
├── exercise_1_1.py          # Prime number checker
├── exercise_1_2.py          # GCD calculator
├── exercise_1_3.py          # Free fall calculator
├── exercise_1_4.py          # Projectile motion analyzer
├── exercise_1_5.py          # Function minimization
├── exercise_1_6.py          # Density calculator
├── run_all_exercises.py     # Main menu runner
└── README.md                # This file
```

## Author

Computational Physics Assignment - Week 1

