import random


# Quiz Questions

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which language is used for Machine Learning?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
        "answer": "A"
    },
    {
        "question": "How many continents are there?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "Who developed Python?",
        "options": [
            "A. Dennis Ritchie",
            "B. James Gosling",
            "C. Guido van Rossum",
            "D. Elon Musk"
        ],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. func"],
        "answer": "C"
    },
    {
        "question": "What is the output of 5 + 3 * 2?",
        "options": ["A. 16", "B. 11", "C. 13", "D. 10"],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. int", "B. string", "C. float", "D. bool"],
        "answer": "D"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. /* */", "C. #", "D. <!-- -->"],
        "answer": "C"
    },
    {
        "question": "Which company developed Windows?",
        "options": ["A. Apple", "B. Google", "C. Microsoft", "D. IBM"],
        "answer": "C"
    }
]

# Main Quiz Function


def start_quiz():

    print("=" * 50)
    print("        WELCOME TO THE QUIZ APP")
    print("=" * 50)

    score = 0

    random.shuffle(questions)

    for number, question in enumerate(questions, start=1):

        print(f"\nQuestion {number}")
        print(question["question"])

        for option in question["options"]:
            print(option)

        answer = input("\nEnter your answer (A/B/C/D): ").upper()

        if answer == question["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong!")
            print(f"Correct Answer: {question['answer']}")

    print("\n" + "=" * 50)
    print("               QUIZ RESULT")
    print("=" * 50)

    print(f"Total Questions : {len(questions)}")
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers   : {len(questions)-score}")

    percentage = (score / len(questions)) * 100

    print(f"Percentage      : {percentage:.2f}%")

    if percentage >= 90:
        print("Grade           : A+")
        print("Excellent!")

    elif percentage >= 75:
        print("Grade           : A")
        print("Very Good!")

    elif percentage >= 60:
        print("Grade           : B")
        print("Good Job!")

    elif percentage >= 40:
        print("Grade           : C")
        print("Keep Practicing!")

    else:
        print("Grade           : F")
        print("Better Luck Next Time!")

# Main Program

while True:

    start_quiz()

    choice = input("\nDo you want to play again? (Y/N): ").upper()

    if choice != "Y":
        print("\nThank you for playing the Quiz App!")
        break