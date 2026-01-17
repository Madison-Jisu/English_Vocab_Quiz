def username():
    """ Receive the user's username and return it
    Input: None
    Output: username"""
    # username stores the user's entered username
    username = str(input("Enter your username: "))
    # valid stores boolean value to check whether the response is valid or not
    valid = False
    while valid == False:
        # If the username is not blank, return the username
        # Else, ask the user to enter the username again
        if username != "":
            valid = True
            return username
        else:
            print("Username cannot be blank. Please enter your username again.")
            username = str(input("Enter your username: "))

def choose_option():
    """Receive the user's choice of quiz and return it
    Input: none
    Output: choice"""
    print("\n-----------------------------------------")
    print("        *English Vocabulary Quiz*        ")
    print("-----------------------------------------")
    print("Choose the quiz you would like to take or view the grade history:")
    print("1 - Matching definition, 2 - Fill in the blank, 3 - Matching synonym\n 4 - Grade History, 5 - Clear grade history, 6 - Exit")

    # choice stores the input value from the user 
    choice = int(input("Enter your choice (1, 2, 3, 4, 5, 6): "))
    print("")

    # valid stores boolean value to check whether the response is valid or not
    valid = False

    while valid == False:
        # If the user input is valid (1, 2, 3, 4, 5, 6), return the choice
        if choice == 1 or choice == 2 or choice == 3 or choice == 4 or choice == 5 or choice == 6:
            valid = True
            return choice
        else:
            print("Invalid response. Please enter 1, 2, 3, 4, 5 or 6.")
            choice = int(input("Enter your choice: ")) 

def user_answer():
    """ Receive the user's answer and return it
    Input: none
    Output: answer
    """
    # answer stores the user input
    answer = str(input("Enter the answer: "))

    # valid stores False to check whether the response is valid or not
    valid = False

    while valid == False:
        # answer_upper stores the uppercase string of the answer
        answer_upper = answer.upper()
        # If the answer is valide response (A, B, C, D, a, b, c, d), return the answer_upper
        if answer_upper == 'A' or answer_upper == 'B' or answer_upper == 'C' or answer_upper == 'D':
            valid = True
            return answer_upper
        else:
            print("Invalid response. Please enter A, B, C, or D.")
            answer = str(input("Enter the answer: "))

def read_print_quiz(filename):
    """Read the question from the textfile with the problem set and store the user's answer
    Input: filename
    Output: answer (list that stores the user's answers)"""

    # Reading the file
    infile = open(filename, "r")
    line = infile.readline()

    # answer is a list that stores the user's response
    answer = []

    # printing stores a boolean value to determine whether or not the text value should be printed 
    printing = False

    while line != "":
        # If the line is "\n" (blank), it stops printing
        # Otherwise it prints the line
        if line == "\n":
            printing = False
        else:
            printing = True

        # If the printing is true, print the line from the file
        # Else, ask user for the response and store it into the "answer" list
        if printing == True:
            print(line)
        else:
            # response stores the value of user's answer
            response = user_answer()
            answer.append(response)

        # Reading the file
        line = infile.readline()
    
    # Getting the user answer for the question 10
    if line == "":
        if not line.strip():
            response = user_answer()
            answer.append(response)

    infile.close()

    return answer

def marking(answer, ans_key_file):
    """Mark the user's response by comparing it with the answers from the answer key text file
    Input: answer (list that stores the user's answers), ans_key_file (name of the answer key file)
    Output: final_grade"""

    # num_question stores the number of question from the user's response
    num_question = len(answer)

    # score stores the user's score on the quiz
    score = 0

    # final_grade stores the user's final grade in percentage
    final_grade = 0

    # Read the file
    infile = open(ans_key_file, "r")
    line = infile.readline()

    # Repeat marking for each question
    for i in range(num_question):
        # If answer is equivalent to the answer on the answer key, add 1 to the score
        if answer[i] == line.strip():
            score += 1
        line = infile.readline()
    
    # Final grade calculation
    final_grade = round((score / num_question) * 100) # (to-do) Round the value to the nearest whole number

    return final_grade