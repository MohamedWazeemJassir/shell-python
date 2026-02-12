import sys, os, subprocess, pathlib, csv, re

BUILTIN_COMMANDS = ["echo", "type", "exit", "pwd", "cd"]

def find_exe(file):
    for path in os.environ["PATH"].split(os.pathsep):
        full_path = os.path.join(path, file)
        if os.path.exists(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return False

def type_command(command):
    if command in BUILTIN_COMMANDS:
        print(f"{command} is a shell builtin")
    else:
        if find_exe(command):
            print(f"{command} is {find_exe(command)}")
        else:
            print(f"{command}: not found")
        
def change_directory(command):
    if command.split()[1] == "~":
        os.chdir(pathlib.Path.home())
    else:
        new_dir = command.split()[1]
        if os.path.exists(new_dir):
            os.chdir(new_dir)
        else:
            print(f"cd: {new_dir}: No such file or directory")
        
def main():
    should_continue = True
    while should_continue:
        sys.stdout.write("$ ")
        command = input()
        if "''" in command:
            command = command.replace("''", "")
        elif "'" in command:
            main_command = command.split()[0]
            pattern = r"'([^']+)'"
            command = main_command + " " + ''.join(re.findall(pattern, command))
            print(command)
        else:
            command = ' '.join(command.split())

        if command=="exit":
            should_continue = False
        elif command=="pwd":
            print(os.getcwd())
        elif command.startswith("cd"):
            change_directory(command)
        elif find_exe(command.split()[0]):
            subprocess.run(command.split())
        elif command.startswith("echo "):
            print(command.replace("echo ", ''))
        elif command.startswith("type "):
            type_command(command.replace("type ", ""))
        else:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
