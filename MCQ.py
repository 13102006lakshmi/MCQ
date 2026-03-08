# Python MCQ Quiz Program

# List of MCQs as dictionaries
questions = [
    {
        "question": "Which of the following is a Python data type?",
        "options": ["1. HTML", "2. int", "3. CSS", "4. XML"],
        "answer": "2"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["1. func", "2. def", "3. function", "4. define"],
        "answer": "2"
    },
    {
        "question": "What is the output of print(2 ** 3) in Python?",
        "options": ["1. 6", "2. 8", "3. 9", "4. 5"],
        "answer": "2"
    },
    {
        "question": "Which operator is used for floor division in Python?",
        "options": ["1. /", "2. //", "3. %", "4. **"],
        "answer": "2"
    },
    {
        "question": "Which of the following is used to start a comment in Python?",
        "options": ["1. //", "2. <!--", "3. #", "4. /*"],
        "answer": "3"
    }
]

# Function to run the quiz
def run_quiz():
    score = 0
    print("Welcome to the Python MCQ Quiz!\n")
    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(option)
        user_answer = input("Enter your answer (1/2/3/4): ")
        if user_answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is {q['answer']}\n")
    print(f"Quiz finished! Your total score is {score}/{len(questions)}")

# Start the quiz
run_quiz()