import argparse
import sys

def calculator(args):
    a = args.a
    b = args.b
    operation = args.o

    if operation == 'add':
        return a + b

    elif operation == 'subtract':
        return a - b

    elif operation == 'multiply':
        return a * b

    elif operation == 'divide':
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero."

    else:
        return "Error: Invalid operation."


parser = argparse.ArgumentParser(description="Simple CLI Calculator")

parser.add_argument("--a", type=float, default=1.0, help="First number")
parser.add_argument("--b", type=float, default=2.0, help="Second number")
parser.add_argument("--o", type=str, default="add",
                    choices=["add", "subtract", "multiply", "divide"],
                    help="Operation type")

args = parser.parse_args()

result = calculator(args)

sys.stdout.write(str(result))

# execute ->>    python command_line_utility.py --a 20 --b 18 --o "subtract"
