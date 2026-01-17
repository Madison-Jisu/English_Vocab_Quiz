def save_results(choice, username, grade, filename="result_history.txt"):
    """Save the username, the type of quiz taken, and the user's mark in the file named "result_history.txt"
    Input: choice (user's choice of quiz, username, grade, filename=result_history.txt(default))
    Output: Returns nothing"""
    # "a" for append mode
    with open(filename, "a") as outfile:
        # If the choice is 1,  print the grade with "Quiz 1"
        # If the choice is 2,  print the grade with "Quiz 2"
        # If the choice is 3,  print the grade with "Quiz 3"
        if choice == 1:
            outfile.write(f"User: {username} | Quiz 1 | Grade: {grade}%\n")
        elif choice == 2:
            outfile.write(f"User: {username} | Quiz 2 | Grade: {grade}%\n")
        else:
            outfile.write(f"User: {username} | Quiz 3 | Grade: {grade}%\n")
    
def print_results(filename="result_history.txt"):
    """Prints out the result_history.txt, which saves the grades history of users
    Input: filename="result_history.txt (default)
    Output: Returns nothing"""
    with open(filename, "r") as infile:
        line = infile.readline()
        # While the line is not empty, print the text in a file
        while line != "":
            print(line, end="")
            line = infile.readline()

def clear_results(filename="result_history.txt"):
    """Clears the grade history on the result_history file while keeping the header
    Input: filename="result_history.txt (default)
    Output: Returns nothing"""
    # Write the header. This overrides the entire content in the text file, which clears the grade history.
    with open(filename, "w") as outfile:
        outfile.write("=========================================\n")
        outfile.write("              GRADE HISTORY\n")
        outfile.write("=========================================\n")