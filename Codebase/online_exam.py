
questions = [
    {
        "question": "Which language is known as the language of the web?",
        "options": {
            "a": "Python",
            "b": "JavaScript",
            "c": "C++",
            "d": "Java"
        },
        "answer": "b"
    },
    {
        "question": "Which data structure stores data in key-value pairs?",
        "options": {
            "a": "List",
            "b": "Tuple",
            "c": "Dictionary",
            "d": "Set"
        },
        "answer": "c"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": {
            "a": "def",
            "b": "function",
            "c": "fun",
            "d": "define"
        },
        "answer": "a"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": {
            "a": "//",
            "b": "/* */",
            "c": "<!-- -->",
            "d": "#"
        },
        "answer": "d"
    },
    {
        "question": "Which function is used to display output in Python?",
        "options": {
            "a": "input()",
            "b": "print()",
            "c": "display()",
            "d": "show()"
        },
        "answer": "b"
    }
]


# 2. Function to display a question

def display_question(question, number):

    print("\n------------------------------------")
    print(f"Question {number}: {question['question']}")

    for option, value in question["options"].items():
        print(f"{option.upper()}. {value}")

    print("------------------------------------")


# 3. Function to accept and validate the answer

def get_answer(number):

    while True:

        answer = input(
            f"Enter your answer for Q{number} "
            "(a/b/c/d or press Enter to skip): "
        ).strip().lower()

        if answer == "":
            print("Question skipped.")
            return "skip"

        elif answer in ["a", "b", "c", "d"]:
            return answer

        else:
            print("Invalid option. Enter a, b, c, d or press Enter to skip.")


# 4. Function to calculate examination results

def calculate_result(answers):

    correct = 0
    wrong = 0
    skipped = 0

    for index, question in enumerate(questions):

        if answers[index] == "skip":
            skipped += 1

        elif answers[index] == question["answer"]:
            correct += 1

        else:
            wrong += 1

    total_marks = len(questions) * 2
    score = correct * 2
    percentage = (score / total_marks) * 100

    return correct, wrong, skipped, score, percentage


# 5. Function to display final result

def display_result(correct, wrong, skipped, score, percentage):

    total_marks = len(questions) * 2

    if percentage >= 40:
        result = "PASS"
    else:
        result = "FAIL"

    print("\n====================================")
    print("          EXAMINATION RESULT")
    print("====================================")

    print(f"Correct Answers : {correct}")
    print(f"Wrong Answers   : {wrong}")
    print(f"Skipped         : {skipped}")

    print("------------------------------------")

    print(f"Score      : {score}/{total_marks}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Result     : {result}")

    print("====================================")
    print("Thank you for attending the exam!")


# 6. Main function to run the examination

def start_exam():

    print("\n====================================")
    print("       ONLINE EXAMINATION SYSTEM")
    print("====================================")

    print("Total Questions : 5")
    print("Marks per Question : 2")
    print("Maximum Marks : 10")
    print("Passing Percentage : 40%")

    print("\nInstructions:")
    print("1. Select option A, B, C or D.")
    print("2. Press Enter to skip a question.")
    print("3. Each correct answer carries 2 marks.")
    print("4. There is no negative marking.")

    input("\nPress Enter to start the examination...")

    answers = []

    # Ask questions one by one
    for index, question in enumerate(questions):

        display_question(question, index + 1)

        answer = get_answer(index + 1)

        answers.append(answer)

    # Calculate and display the result
    correct, wrong, skipped, score, percentage = calculate_result(answers)

    display_result(correct, wrong, skipped, score, percentage)


# 7. Program execution starts here

if __name__ == "__main__":
    start_exam()
