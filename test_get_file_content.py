from functions.get_file_content import get_file_content

def run_tests():
    print("Result for lorem.txt:")
    result = get_file_content("calculator", "lorem.txt")
    print(result)

    print("Result for main.py:")
    result = get_file_content("calculator", "main.py")
    print(result)

    print("Result for pkg/calculator.py:")
    result = get_file_content("calculator", "pkg/calculator.py")
    print(result)

    print("Result for /bin/cat:")
    result = get_file_content("calculator", "/bin/cat")
    print(result)

    print("Result for pkg/does_not_exist.py:")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result)

if __name__ == "__main__":
    run_tests()
