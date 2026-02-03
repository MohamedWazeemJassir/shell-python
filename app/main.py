import sys

BUILTIN_COMMANDS = ["echo", "type", "exit"]

def main():
    should_exit = True
    while should_exit:
        sys.stdout.write("$ ")
        command = input()
        if command=="exit":
            should_exit =  False
        elif command.startswith("echo "):
            print(command.replace("echo ", ''))
        elif command.startswith("type "):
            command = command.replace("type ", "")
            if command in BUILTIN_COMMANDS:
                print(f"{command} is a shell builtin")
            else:
                print(f"{command} not found")
        else:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
