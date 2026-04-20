
# Project 1 — Temperature Converter
# Author: Muhammed Emin Kalkan
 

# Instructions:
#   1. Read the README.md in this folder first.
#   2. Fill in the missing lines below.
#   3. Test with: 0°C → 32°F | 100°C → 212°F | -40°C → -40°F


try:
    # Show menu
    print("Convert: (1) Celsius → Fahrenheit  (2) Fahrenheit → Celsius")
    choice = input("Choice: ")
    
    if choice == "1":
        # Celsius to Fahrenheit

        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C = {fahrenheit}°F")
    
    elif choice == "2":
        
        # Fahrenheit to Celsius
        fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit}°F = {celsius}°C")
    
    else:
        print("Invalid choice! Please enter 1 or 2.")

except ValueError:
    print("❌ Error! Please enter a valid number.")

