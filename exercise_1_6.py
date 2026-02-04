"""
Exercise 1.6: Density Calculator
Calculate the density of a material and identify it from a table.

Density = Mass / Volume

Given: A cube weighing 858 g with volume 40 cm^3
"""


# Material density table (g/cm^3)
MATERIALS = {
    "lithium": 0.534,
    "ice": 0.920,
    "coal": (1.1, 1.4),  # range
    "magnesium": 1.7,
    "granite": (2.6, 2.7),  # range
    "aluminum": 2.7,
    "steel": 7.8,
    "iron": 7.8,
    "copper": (8.3, 9.0),  # range
    "lead": 11.3,
    "uranium": 18.7,
    "gold": 19.3,
    "platinum": 21.4,
    "osmium": 22.6,
    "iridium": 22.6
}


def calculate_density(mass, volume):
    """
    Calculate density given mass and volume.
    
    Args:
        mass: Mass in grams
        volume: Volume in cm^3
        
    Returns:
        Density in g/cm^3
    """
    if volume <= 0:
        raise ValueError("Volume must be positive")
    
    return mass / volume


def find_closest_material(density):
    """
    Find the material that best matches the calculated density.
    
    Args:
        density: Calculated density in g/cm^3
        
    Returns:
        Tuple of (material_name, material_density, difference)
    """
    closest_material = None
    min_difference = float('inf')
    material_density_value = None
    
    for material, density_value in MATERIALS.items():
        if isinstance(density_value, tuple):
            # For ranges, use the midpoint
            midpoint = (density_value[0] + density_value[1]) / 2
            difference = abs(density - midpoint)
            
            # Also check if density falls within the range
            if density_value[0] <= density <= density_value[1]:
                difference = 0  # Exact match within range
        else:
            midpoint = density_value
            difference = abs(density - density_value)
        
        if difference < min_difference:
            min_difference = difference
            closest_material = material
            material_density_value = density_value
    
    return closest_material, material_density_value, min_difference


def main():
    """Main function for density calculation."""
    print("=" * 70)
    print("Exercise 1.6: Density Calculator and Material Identifier")
    print("=" * 70)
    
    # Required calculation: cube with mass 858g and volume 40 cm^3
    print("\n" + "-" * 70)
    print("Required calculation:")
    print("-" * 70)
    
    mass_given = 858  # grams
    volume_given = 40  # cm^3
    
    density_given = calculate_density(mass_given, volume_given)
    
    print(f"Cube mass: {mass_given} g")
    print(f"Cube volume: {volume_given} cm^3")
    print(f"Calculated density: {density_given:.3f} g/cm^3")
    
    material, material_density, difference = find_closest_material(density_given)
    
    print("\n" + "-" * 70)
    print("Material identification:")
    print("-" * 70)
    
    if isinstance(material_density, tuple):
        print(f"Closest material: {material.upper()}")
        print(f"Material density range: {material_density[0]} - {material_density[1]} g/cm^3")
        if material_density[0] <= density_given <= material_density[1]:
            print(f"Result: EXACT MATCH (density falls within range)")
        else:
            print(f"Difference from range midpoint: {difference:.3f} g/cm^3")
    else:
        print(f"Closest material: {material.upper()}")
        print(f"Material density: {material_density} g/cm^3")
        print(f"Difference: {difference:.3f} g/cm^3")
    
    # Show all materials sorted by density
    print("\n" + "-" * 70)
    print("Complete material density table:")
    print("-" * 70)
    print(f"{'Material':<15} {'Density (g/cm^3)':<20} {'Difference':<15}")
    print("-" * 70)
    
    # Create a sorted list for display
    material_list = []
    for mat, dens in MATERIALS.items():
        if isinstance(dens, tuple):
            midpoint = (dens[0] + dens[1]) / 2
            diff = abs(density_given - midpoint)
            material_list.append((mat, f"{dens[0]}-{dens[1]}", midpoint, diff))
        else:
            diff = abs(density_given - dens)
            material_list.append((mat, f"{dens}", dens, diff))
    
    material_list.sort(key=lambda x: x[2])
    
    for mat, dens_str, dens_val, diff in material_list:
        marker = " <-- MATCH" if mat == material else ""
        print(f"{mat:<15} {dens_str:<20} {diff:>8.3f}{marker}")
    
    # Allow user to calculate for their own values
    print("\n" + "=" * 70)
    print("Calculate density for your own object:")
    print("=" * 70)
    
    while True:
        try:
            user_input = input("\nEnter mass in grams [or 'q' to quit]: ")
            if user_input.lower() == 'q':
                break
            
            mass = float(user_input)
            volume = float(input("Enter volume in cm^3: "))
            
            density = calculate_density(mass, volume)
            material, material_density, difference = find_closest_material(density)
            
            print(f"\nCalculated density: {density:.3f} g/cm^3")
            print(f"Closest material: {material}")
            
        except ValueError as e:
            print(f"Invalid input: {e}")


if __name__ == "__main__":
    main()

