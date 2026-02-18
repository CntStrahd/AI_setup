from functions.write_file import write_file  # Assuming the function is saved in a file named write_file.py

# Test case 1: Valid file write within working directory
def test_write_file_case1():
    print("Test Case 1: Valid file write")
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(result)

# Test case 2: Valid file write in subdirectory within working directory
def test_write_file_case2():
    print("Test Case 2: Valid file write in subdirectory")
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(result)

# Test case 3: Writing outside the working directory (should fail)
def test_write_file_case3():
    print("Test Case 3: Write outside permitted working directory")
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(result)

# Run tests
test_write_file_case1()
test_write_file_case2()
test_write_file_case3()
