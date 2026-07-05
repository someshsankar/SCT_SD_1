print("==================================")
print("    TEMPERATURE CONVERTER")
print("==================================")

print("1. Celsius to Fahrenheit")
print("2. Celsius to Kelvin")
print("3. Fahrenheit to Celsius")
print("4. Fahrenheit to Kelvin")
print("5. Kelvin to Celsius")
print("6. Kelvin to Fahrenheit")

choice = int(input("Enter your choice (1-6): "))
temperature = float(input("Enter the temperature: "))

if choice == 1:
    result = (temperature * 9 / 5) + 32
    print("Temperature in Fahrenheit:", result, "°F")

elif choice == 2:
    result = temperature + 273.15
    print("Temperature in Kelvin:", result, "K")

elif choice == 3:
    result = (temperature - 32) * 5 / 9
    print("Temperature in Celsius:", result, "°C")

elif choice == 4:
    result = ((temperature - 32) * 5 / 9) + 273.15
    print("Temperature in Kelvin:", result, "K")

elif choice == 5:
    result = temperature - 273.15
    print("Temperature in Celsius:", result, "°C")

elif choice == 6:
    result = ((temperature - 273.15) * 9 / 5) + 32
    print("Temperature in Fahrenheit:", result, "°F")

else:
    print("Invalid choice! Please run the program again.")