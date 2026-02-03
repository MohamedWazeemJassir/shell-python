import sys


def main():
    should_exit = True
    while should_exit:
        sys.stdout.write("$ ")
        command = input()
        if command=="exit":
            should_exit =  False
        else:
            print(f"{command}: command not found")

if __name__ == "__main__":
    main()
