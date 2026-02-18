from functions.get_files_info import get_files_info

def test_get_files_info():
    # Test case 1: Current directory of "calculator"
    print(get_files_info("calculator", "."))

    # Test case 2: "pkg" directory inside "calculator"
    print(get_files_info("calculator", "pkg"))

    # Test case 3: Invalid directory outside "calculator" (e.g., "/bin")
    print(get_files_info("calculator", "/bin"))

    # Test case 4: Parent directory outside "calculator" (e.g., "../")
    print(get_files_info("calculator", "../"))

if __name__ == "__main__":
    test_get_files_info()