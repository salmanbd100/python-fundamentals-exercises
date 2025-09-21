# Temperature Converter: Convert a list of temperatures in Celsius to Fahrenheit.

# Celsius to Fahrenheit formula: (°C × 9/5) + 32 = °F

celsius = [0, 20, 37, 100]

fahrenheit = [(temp * 9/5) + 32 for temp in celsius]

print(fahrenheit)