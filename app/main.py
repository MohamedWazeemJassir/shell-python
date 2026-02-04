import sys
import os

BUILTIN_COMMANDS = ["echo", "type", "exit"]
PATH = os.environ["PATH"]

def find_path(file):
    for path in os.environ["PATH"].split(os.pathsep):
        full_path = os.path.join(path, file)
        if os.path.exists(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return False

def type_command(command):
    if command in BUILTIN_COMMANDS:
        print(f"{command} is a shell builtin")
    else:
        if find_path(command):
            print(f"{command} is {find_path(command)}")
        else:
            print(f"{command}: not found")
        
def main():
    should_continue = True
    while should_continue:
        sys.stdout.write("$ ")
        command = input()
        if command=="exit":
            should_continue =  False
        elif command.startswith("echo "):
            print(command.replace("echo ", ''))
        elif command.startswith("type "):
            type_command(command.replace("type ", ""))
        else:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
