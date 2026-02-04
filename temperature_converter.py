# Temperature Conversion Program
# Converts between Celsius, Fahrenheit, and Kelvin

print("===================================")
print("   🌡 TEMPERATURE CONVERTER 🌡")
print("===================================")

temperature = float(input("Enter temperature value: "))
unit = input("Enter unit (C / F / K): ").upper()

if unit == "C":
    fahrenheit = (temperature * 9/5) + 32
    kelvin = temperature + 273.15

    print("\nConverted Values:")
    print("Fahrenheit:", round(fahrenheit, 2), "°F")
    print("Kelvin:", round(kelvin, 2), "K")

elif unit == "F":
    celsius = (temperature - 32) * 5/9
    kelvin = celsius + 273.15

    print("\nConverted Values:")
    print("Celsius:", round(celsius, 2), "°C")
    print("Kelvin:", round(kelvin, 2), "K")

elif unit == "K":
    celsius = temperature - 273.15
    fahrenheit = (celsius * 9/5) + 32

    print("\nConverted Values:")
    print("Celsius:", round(celsius, 2), "°C")
    print("Fahrenheit:", round(fahrenheit, 2), "°F")

else:
    print("\n❌ Invalid input!")
    print("Please enter unit as C, F, or K only.")
