
print("================================")
print("       WELCOME TO QUIZ GAME")
print("================================")

questions = [
    {
        "question": "Which language is used for Data Science?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. PHP"],
        "answer": "A"
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. Boolean", "D. List"],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /*", "D. &"],
        "answer": "B"
    },
    {
        "question": "Which function displays output in Python?",
        "options": ["A. input()", "B. print()", "C. show()", "D. display()"],
        "answer": "B"
    }
]

score = 0
total_questions = len(questions)

for i, q in enumerate(questions, 1):

    print("\nQuestion", i, "of", total_questions)
    print(q["question"])

    for option in q["options"]:
        print(option)

    # Validate user input
    while True:
        user_answer = input(
            "Enter your answer (A/B/C/D): "
        ).strip().upper()

        if user_answer in ["A", "B", "C", "D"]:
            break

        print("Invalid input! Please enter A, B, C, or D.")

    # Check answer
    if user_answer == q["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"])

# Display final result
percentage = (score / total_questions) * 100

print("\n================================")
print("          QUIZ COMPLETED")
print("================================")
print("Your Score:", score, "/", total_questions)
print("Percentage:", round(percentage, 2), "%")

if percentage >= 80:
    print("Excellent performance!")
elif percentage >= 50:
    print("Good effort! Keep learning.")
else:
    print("Keep practicing. You can improve!")

print("Thank you for playing!")
