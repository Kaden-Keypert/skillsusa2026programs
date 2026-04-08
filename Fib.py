    # Fibonacci Sequence Generator
    # This script simulates a command-line tool that generates Fibonacci sequences
    # based on user input with various formatting options.
while True:
    command = input("command: ")

    if command.startswith("./Fibonacci-gen"):
        command = command[len("./Fibonacci-gen"):].strip()
        args = command.split()

        # Initialize vars
        count = None
        one_line = False
        numbering = False
        last_only = False
        show_help = False

        # Parse command-line arguments
        i = 0
        while i < len(args):
            arg = args[i]
            if arg in ("--help", "-h"):
                show_help = True
                i += 1
            elif arg in ("--count", "-c"):
                i += 1
                if i >= len(args):
                    print("Error: --count requires a numeric value.")
                    break
                try:
                    count = int(args[i])
                except ValueError:
                    print(f"Error: invalid count value '{args[i]}'.")
                    break
                i += 1
            elif arg == "--one-line":
                one_line = True
                i += 1
            elif arg == "--numbering":
                numbering = True
                i += 1
            elif arg == "--last-only":
                last_only = True
                i += 1
            else:
                # If no count set yet, try to parse as a plain number
                if count is None:
                    try:
                        count = int(arg)
                        i += 1
                        continue
                    except ValueError:
                        pass
                print(f"Error: unknown argument '{arg}'. Use --help for usage.")
                break
        else:
            # If parsing succeeded, handle the options
            if show_help:
                print("Help for Fibonacci generator:")
                print("--help, -h Print this help")
                print("--count, -c Calculate to this many places.")
                print("Example: 0, 1, 1, 2, 3, 5 is the result of -c 6")
                print("--one-line Print all numbers on one line separated by commas.")
                print("Without this option, each number is printed on a new line.")
                print("--numbering Prefix each number with its placement.")
                print("Example: -c 6 --numbering --one-line => 1:0, 2:1, 3:1, 4:2, 5:3, 6:5")
                print("--last-only Only print the last number in the sequence")
            elif count is None:
                print("Error: count is required. Use --count <n> or provide a number.")
            elif count < 0:
                print("Error: count must be zero or a positive integer.")
            else:
                # Function to generate Fibonacci sequence
                def fibonacci(n):
                    if n <= 0:
                        return []
                    sequence = [0]
                    if n == 1:
                        return sequence
                    sequence.append(1)
                    while len(sequence) < n:
                        sequence.append(sequence[-1] + sequence[-2])
                    return sequence

                # Generate the sequence
                sequence = fibonacci(count)

                # Output based on options
                if last_only:
                    print(sequence[-1] if sequence else "")
                else:
                    output_items = []
                    for index, value in enumerate(sequence, start=1):
                        item = f"{value}"
                        if numbering:
                            item = f"{index}:{value}"
                        output_items.append(item)

                    if one_line:
                        print(", ".join(output_items))
                    else:
                        for item in output_items:
                            print(item)
