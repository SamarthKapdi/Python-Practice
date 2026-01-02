import math

def area(radius):
    return math.pi * radius * radius

def perimeter(radius):
    return 2 * math.pi * radius

def main():
    try:
        r = float(input("Radius: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    if r < 0:
        print("Radius cannot be negative.")
        return
    print(f"Area: {area(r):.4f}")
    print(f"Perimeter (circumference): {perimeter(r):.4f}")

if __name__ == "__main__":
    main()