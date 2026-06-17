# Circumfrence of a circle
import math
def circumference(radius):
    return 2 * math.pi * radius
# Area of a circle
def area(radius):
    return math.pi * radius ** 2
# Main function to get user input and display results
def main():
    radius = float(input("Enter the radius of the circle: "))
    print(f"Circumference: {circumference(radius):.2f}")
    print(f"Area: {area(radius):.2f}")
if __name__ == "__main__":    main()
