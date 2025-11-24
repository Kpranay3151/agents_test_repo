import sys
import os

# Add the src directory to the python path so we can import calculator
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from calculator import Calculator

def main():
    calc = Calculator()
    print("Simple Calculator CLI")
    print("---------------------")
    print("Operations: +, -, *, /")
    print("Type 'exit' to quit.")

    while True:
        try:
            expression = input("\nEnter expression (e.g., 2 + 2): ")
            if expression.lower() == 'exit':
                break
            
            parts = expression.split()
            if len(parts) != 3:
                print("Invalid format. Use: number operator number")
                continue
            
            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])

            if op == '+':
                result = calc.add(a, b)
            elif op == '-':
                result = calc.subtract(a, b)
            elif op == '*':
                result = calc.multiply(a, b)
            elif op == '/':
                result = calc.divide(a, b)
            else:
                print(f"Unknown operator: {op}")
                continue
            
            print(f"Result: {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
