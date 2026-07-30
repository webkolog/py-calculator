import math

class ProfessionalCalculator:
    def __init__(self):
        # List to keep track of the operations performed
        self.history = []

    def add_to_history(self, operation, result):
        self.history.append(f"{operation} = {result}")

    def show_history(self):
        if not self.history:
            print("\nAll clear! No operation history yet.")
        else:
            print("\n--- OPERATION HISTORY ---")
            for index, operation in enumerate(self.history, 1):
                print(f"{index}. {operation}")
            print("-------------------------")

    # --- Basic Operations ---
    def add(self, a, b):
        result = a + b
        self.add_to_history(f"{a} + {b}", result)
        return result

    def subtract(self, a, b):
        result = a - b
        self.add_to_history(f"{a} - {b}", result)
        return result

    def multiply(self, a, b):
        result = a * b
        self.add_to_history(f"{a} * {b}", result)
        return result

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Error: A number cannot be divided by zero!")
        result = a / b
        self.add_to_history(f"{a} / {b}", result)
        return result

    # --- Advanced Operations ---
    def power(self, base, exponent):
        result = math.pow(base, exponent)
        self.add_to_history(f"{base}^{exponent}", result)
        return result

    def square_root(self, number):
        if number < 0:
            raise ValueError("Error: Cannot take the square root of a negative number!")
        result = math.sqrt(number)
        self.add_to_history(f"√{number}", result)
        return result

    def logarithm(self, number, base=10):
        if number <= 0 or base <= 0 or base == 1:
            raise ValueError("Error: Values violate logarithmic rules!")
        result = math.log(number, base)
        self.add_to_history(f"log_{base}({number})", result)
        return result


# --- User Interface Loop ---
def main_menu():
    calc = ProfessionalCalculator()
    
    while True:
        print("\n=== PROFESSIONAL CALCULATOR ===")
        print("1. Addition (+)      5. Power (x^y)")
        print("2. Subtraction (-)   6. Square Root (√x)")
        print("3. Multiplication (*)7. Logarithm (log)")
        print("4. Division (/)      8. Operation History")
        print("0. Exit")
        
        choice = input("Please select the operation you want to perform: ").strip()
        
        if choice == "0":
            print("Exiting the program. Have a nice day!")
            break
            
        if choice == "8":
            calc.show_history()
            continue

        try:
            # Operations requiring two parameters
            if choice in ["1", "2", "3", "4", "5"]:
                num1 = float(input("Enter 1st number: "))
                num2 = float(input("Enter 2nd number: "))
                
                if choice == "1": print(f"Result: {calc.add(num1, num2)}")
                elif choice == "2": print(f"Result: {calc.subtract(num1, num2)}")
                elif choice == "3": print(f"Result: {calc.multiply(num1, num2)}")
                elif choice == "4": print(f"Result: {calc.divide(num1, num2)}")
                elif choice == "5": print(f"Result: {calc.power(num1, num2)}")

            # Operations requiring one parameter
            elif choice == "6":
                num = float(input("Enter the number: "))
                print(f"Result: {calc.square_root(num)}")
                
            elif choice == "7":
                num = float(input("Number for logarithm: "))
                base_input = input("Base (Leave empty for default 10): ").strip()
                base = float(base_input) if base_input else 10
                print(f"Result: {calc.logarithm(num, base)}")
                
            else:
                print("Invalid choice! Please enter a number from the menu.")
                
        except ValueError as e:
            # Catches both conversion errors (e.g., entering 'abc') and mathematical definition errors
            print(f"\n[ERROR] You entered an invalid input or violated a math rule: {e}")
        except ZeroDivisionError as e:
            print(f"\n[ERROR] {e}")
        except Exception as e:
            print(f"\n[Unexpected Error] {e}")

if __name__ == "__main__":
    main_menu()