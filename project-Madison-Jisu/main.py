import english_vocab_quiz
import save_result

def main():
    # File names
    quiz_1 = "quiz_1_synonym.txt"
    quiz_2 = "quiz_2_fill_blank.txt"
    quiz_3 = "quiz_3_definition.txt"
    quiz_1_ans = "quiz_1_synonym_ans.txt"
    quiz_2_ans = "quiz_2_fill_blank_ans.txt"
    quiz_3_ans = "quiz_3_definition_ans.txt"

    # user stores the username of the user
    user = english_vocab_quiz.username()

    while True:
        # choice stores the user's choice of quiz
        choice = english_vocab_quiz.choose_option()

        # if the choice is 1, provide quiz 1 (matching synonym)
        # else if the choice is 2, provide quiz 2 (fill-in-the-blank)
        # else if the choice is 3, provide quiz 3 (matching definition)
        # else if the choice is 4, print grade history
        # else if the choice is 5, clears the grade history
        # else (choice is 6), exit the program
        if choice == 1:
            print_save(user, quiz_1, quiz_1_ans, choice)
        
        elif choice == 2:
            print_save(user, quiz_2, quiz_2_ans, choice)
        
        elif choice == 3:
            print_save(user, quiz_3, quiz_3_ans, choice)
        
        elif choice == 4:
            save_result.print_results()
        
        elif choice == 5:
            save_result.clear_results()
            print("Grade history has been cleared successfully.\n")
        else:
            print("Exiting program.")
            break

def print_save(user, quiz, quiz_ans, choice):
    """Call the read_print_quiz function, print the grade the user got on the quiz, 
    and save this result in the result_history file
    Input: user (username), quiz (quiz file), quiz_ans (quiz answer key file), choice
    Output: Returns nothing"""
    # answer stores the user's response in a list
    answer = english_vocab_quiz.read_print_quiz(quiz)
    # grade stores the user's mark on the quiz
    grade = english_vocab_quiz.marking(answer, quiz_ans)
    # Print grade in percentage form
    print(f"{user} scored: {grade}%")

    # Save the quiz grade in the result_history.txt
    save_result.save_results(choice, user, grade)


if __name__ == "__main__":
    main()