def print_welcome_message():
    """Displays the welcome banner."""
    print("\n===== Temperature Converter =====\n")

def get_temperature():
    """Prompts the user for a temperature value and validates it."""
    while True:
        try:
            temp_str = input("Enter temperature: ")
            temp_val = float(temp_str)
            return temp_val
        except ValueError:
            print("Error: Please enter a valid number for the temperature.\n")

def get_unit():
    """Prompts the user for a temperature unit and validates it."""
    valid_units = ['C', 'F', 'K']
    while True:
        unit = input("Enter unit (C/F/K): ").strip().upper()
        if unit in valid_units:
            return unit
        else:
            print("Error: Invalid unit. Please enter 'C', 'F', or 'K'.\n")

def convert_celsius(celsius):
    """Converts Celsius to Fahrenheit and Kelvin."""
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return fahrenheit, kelvin

def convert_fahrenheit(fahrenheit):
    """Converts Fahrenheit to Celsius and Kelvin."""
    celsius = (fahrenheit - 32) * 5/9
    kelvin = (fahrenheit - 32) * 5/9 + 273.15
    return celsius, kelvin

def convert_kelvin(kelvin):
    """Converts Kelvin to Celsius and Fahrenheit."""
    celsius = kelvin - 273.15
    fahrenheit = (kelvin - 273.15) * 9/5 + 32
    return celsius, fahrenheit

def display_results(val1, unit1_str, val2, unit2_str):
    """Formats and prints the conversion results."""
    print("\nConverted Temperatures:")
    
    # We check if the unit is Kelvin, it shouldn't have a degree symbol
    if unit1_str == 'K':
        print(f"Kelvin: {val1:.2f} {unit1_str}")
    else:
        name1 = "Fahrenheit" if "F" in unit1_str else "Celsius"
        print(f"{name1}: {val1:.2f} {unit1_str}")
        
    if unit2_str == 'K':
        print(f"Kelvin: {val2:.2f} {unit2_str}\n")
    else:
        name2 = "Fahrenheit" if "F" in unit2_str else "Celsius"
        print(f"{name2}: {val2:.2f} {unit2_str}\n")


def main():
    print_welcome_message()
    
    while True:
        # 1. Ask the user to enter a temperature value.
        temperature = get_temperature()
        
        # 2. Ask the user to enter the unit of the temperature.
        unit = get_unit()
        
        # 3. Convert the temperature into the other two units.
        # 4. Display the converted values clearly.
        if unit == 'C':
            f, k = convert_celsius(temperature)
            display_results(f, '°F', k, 'K')
            
        elif unit == 'F':
            c, k = convert_fahrenheit(temperature)
            display_results(c, '°C', k, 'K')
            
        elif unit == 'K':
            # Handle edge case where Kelvin cannot be logically negative
            if temperature < 0:
                print("\nError: Absolute zero is 0 K. Kelvin cannot be negative.\n")
                continue
                
            c, f = convert_kelvin(temperature)
            display_results(c, '°C', f, '°F')

        # 9. Add a loop so the user can perform multiple conversions
        while True:
            choice = input("Do you want another conversion? (yes/no): ").strip().lower()
            if choice in ['yes', 'y', 'no', 'n']:
                break
            else:
                print("Please answer 'yes' or 'no'.")
                
        if choice in ['no', 'n']:
            print("\nThank you for using the Temperature Converter. Goodbye!\n")
            break
        else:
            print("\n" + "-" * 35 + "\n")

if __name__ == "__main__":
    main()
