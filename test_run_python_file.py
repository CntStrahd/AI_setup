from functions.run_python_file import run_python_file  # Import the function

# Test case 1: Run the main Python file (should print usage instructions)
def test_run_python_file_case1():
    print("Test Case 1: Run main.py")
    result = run_python_file("calculator", "main.py")
    print(result)

# Test case 2: Run the main Python file with arguments (should perform calculation)
def test_run_python_file_case2():
    print("Test Case 2: Run main.py with arguments")
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)

# Test case 3: Run a test file (should run tests)
def test_run_python_file_case3():
    print("Test Case 3: Run tests.py")
    result = run_python_file("calculator", "tests.py")
    print(result)

# Test case 4: Attempt to run a Python file outside the working directory
def test_run_python_file_case4():
    print("Test Case 4: File outside working directory")
    result = run_python_file("calculator", "../main.py")
    print(result)

# Test case 5: Attempt to run a nonexistent Python file
def test_run_python_file_case5():
    print("Test Case 5: Nonexistent file")
    result = run_python_file("calculator", "nonexistent.py")
    print(result)

# Test case 6: Attempt to run a non-Python file
def test_run_python_file_case6():
    print("Test Case 6: Non-Python file")
    result = run_python_file("calculator", "lorem.txt")
    print(result)

# Run tests
test_run_python_file_case1()
test_run_python_file_case2()
test_run_python_file_case3()
test_run_python_file_case4()
test_run_python_file_case5()
test_run_python_file_case6()
