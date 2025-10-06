# Problem-8: Command-line Calculator
# Build a CLI tool that takes command add 5 7 and returns 12.
# Hint: Parse input().split() and use if/elif for commands.

def calculator():
    parts = input("Enter command: ").split()
    cmd, x, y = parts[0], int(parts[1]), int(parts[2])
    if cmd == "add":
        return x + y
    elif cmd == "sub":
        return x - y
    elif cmd == "mul":
        return x * y
    elif cmd == "div":
        return x / y if y != 0 else "Error: Division by zero"

if __name__ == "__main__":
    print(calculator())
