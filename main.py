questions = (
    "Which planet has iron rain?: ",
    "Who was the first person to walk on the Moon?: ",
    "What is the largest animal to ever live on Earth?: ",
    "Which theory states that time is not constant?: ",
    "What is the deepest place in the ocean?: "
)

# Each question has its own tuple of options
options = (
    ("A. Mercury", "B. Venus", "C. WASP-76b", "D. Mars"),  # Q1
    ("A. Yuri Gagarin", "B. Neil Armstrong", "C. Buzz Aldrin", "D. Michael Collins"),  # Q2
    ("A. Elephant", "B. Blue whale", "C. Giraffe", "D. Dinosaur"),  # Q3
    ("A. Quantum Mechanics", "B. Theory of Relativity", "C. Newtonian Mechanics", "D. String Theory"),  # Q4
    ("A. Mariana Trench", "B. Tonga Trench", "C. Puerto Rico Trench", "D. Java Trench")  # Q5
)

answers = ("C","B","B","B","A")  # Correct answers
guesses = []
score = 0

# Loop through questions
for question_number in range(len(questions)):
    print("-------------------------")
    print(questions[question_number])
    for option in options[question_number]:
        print(option)
    guess = input("Enter (A,B,C,D): ").upper()
    guesses.append(guess)
    if guess == answers[question_number]:
        score += 1
        print("You guessed right!")
    else:
        print("Sorry, you did not guess right!")
        print(f"{answers[question_number]} is the correct answer!")

# Final score
print("-------------------------")
print(f"Your score is: {score}/{len(questions)}")
