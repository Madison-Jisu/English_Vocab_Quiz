
# Instructions

**Overview**: The English Vocabulary Quiz allows users to assess their vocabulary by taking three types of quizzes, including matching synonyms, fill-in-the-blank, and matching definitions.

1. Starting the program: To start the program, enter "python3 main.py."
2. Username: Enter the user's username, which will be used to display the grade history.
3. The program provides 6 directories: 1 - Matching definition, 2 - Fill in the blank, 3 - Matching synonym, 4 - Grade History, 5 - Clear grade history, 6 - Exit. Enter the corresponding number to navigate to the directory the user would like to visit. The user returns to the menu once the program is complete in the selected directory and can choose to navigate to other directories.

## Directory Explanations:
### Directory 1 to 3 (1 - Matching definition, 2 - Fill in the blank, 3 - Matching synonym):
- The quiz consists of 10 multiple-choice questions with four options (A, B, C, D).
- If one of the quizzes is selected, each question will be printed, and the user is allowed to enter the answer for that question. This process is repeated for 10 questions.
- After entering the response for the 10th question, the user's mark on the quiz is printed in percentages. This follows the format "{username} scored: {mark}%."

### Directory 4 (4 - Grade History)
- When the user takes the quiz, their username and their mark are automatically recorded in the text file. The grade history can be viewed by selecting 4.
- Grade history is reported in the format "User: {username} | Quiz {number} | Grade: {grade}%."

### Directory 5 (5 - Clear grade history)
- This allows the user to clear the grade history. 
- NOTE: Once the grade history is cleared, it cannot be reverted.

### Directory 6 (6 - Exit)
- The user can exit the program by entering 6.