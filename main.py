import sys
from calculator import Calculator

def main():
    calc = Calculator()
    print("Welcome to the CLI Calculator!")
    print("Supports basic arithmetic (+, -, *, /) and arrays (e.g., [1, 2] + [3, 4]).")
    print("Type 'exit' or 'quit' to stop.")

    while True:
        try:
            expression = input("calc > ").strip()
            if not expression:
                continue
            if expression.lower() in ['exit', 'quit']:
                break
            
            result = calc.evaluate(expression)
            print(f"Result: {result}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
