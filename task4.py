def celsius_to_fahrenheit(celsius):
    """Converts Celsius to Fahrenheit."""
    # Formula: F = C * (9/5) + 32
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Converts Fahrenheit to Celsius."""
    # Formula: C = (F - 32) * 5/9
    return (fahrenheit - 32) * 5/9

def temperature_converter():
    """Main function for the temperature conversion program."""
    print("--- Temperature Converter ---")
    
    while True:
        print("\nChoose conversion direction:")
        print("1: Celsius (°C) to Fahrenheit (°F)")
        print("2: Fahrenheit (°F) to Celsius (°C)")
        print("3: Exit")
        
        choice = input("Enter choice (1 or 2): ")

        if choice == '3':
            print("Exiting converter. Have a great day!")
            break

        if choice not in ('1', '2'):
            print("Invalid choice. Please enter 1, 2, or 3.")
            continue
            
        try:
            temp_input = float(input("Enter the temperature value: "))
            
            if choice == '1':
                # Convert C to F
                result = celsius_to_fahrenheit(temp_input)
                print(f"\n{temp_input}°C is equal to {result:.2f}°F")
            
            elif choice == '2':
                # Convert F to C
                result = fahrenheit_to_celsius(temp_input)
                print(f"\n{temp_input}°F is equal to {result:.2f}°C")
                
        except ValueError:
            print("Invalid input. Please enter a numerical temperature value.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

# Run the converter
temperature_converter()