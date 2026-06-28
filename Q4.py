# ==========================================
# QUIZ AND EXAMINATION SYSTEM
# ==========================================

# Function to load questions
def load_questions():
    questions = [
        ("Which data type is IMMUTABLE in Python?",
         "List", "Dictionary", "Tuple", "Set", "C"),

        ("Which keyword is used to define a function in Python?",
         "func", "define", "def", "function", "C"),

        ("Which loop is used when the number of iterations is known?",
         "while", "for", "do-while", "repeat", "B"),

        ("Which symbol is used for comments in Python?",
         "//", "#", "/* */", "@", "B"),

        ("Which data type stores True or False values?",
         "int", "float", "bool", "str", "C"),

        ("Which function is used to get input from the user?",
         "scan()", "input()", "get()", "read()", "B"),

        ("Which operator is used for exponentiation?",
         "*", "^", "**", "//", "C"),

        ("Which collection does not allow duplicate values?",
         "List", "Tuple", "Dictionary", "Set", "D"),

        ("Which keyword is used to create a class?",
         "object", "define", "class", "create", "C"),

        ("Which function returns the length of a string?",
         "size()", "count()", "len()", "length()", "C")
    ]
    return questions


# Function to display question
def display_question(question, a, b, c, d):
    print("\n" + question)
    print("A.", a)
    print("B.", b)
    print("C.", c)
    print("D.", d)


# Function to get valid answer
def get_answer():
    while True:
        answer = input("Enter your answer (A/B/C/D): ").upper().strip()

        if answer in ["A", "B", "C", "D"]:
            return answer
        else:
            print("Invalid Choice! Enter only A, B, C or D.")


# Function to calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# Function to show result report
def show_report(name, roll, score, total, percentage, grade):
    print("\n========== RESULT REPORT ==========")
    print("Student Name :", name)
    print("Roll Number  :", roll)
    print("Score        :", score, "/", total)
    print("Percentage   :", round(percentage, 2), "%")
    print("Grade        :", grade)

    if percentage >= 50:
        print("Result       : PASS")
    else:
        print("Result       : FAIL")


# Function to show wrong answers
def show_wrong_answers(wrong_answers):
    if len(wrong_answers) == 0:
        print("\nExcellent! No wrong answers.")
        return

    print("\n======= WRONG ANSWERS REVIEW =======")

    for item in wrong_answers:
        print("\nQuestion :", item[0])
        print("Your Answer :", item[1])
        print("Correct Answer :", item[2])


# Main Program
print("===================================")
print("      PYTHON QUIZ SYSTEM")
print("===================================")

student_name = input("Enter Student Name: ")

while True:
    try:
        roll_no = int(input("Enter Roll Number: "))
        break
    except ValueError:
        print("Please enter a valid integer roll number.")

questions = load_questions()

score = 0
wrong_answers = []

# Quiz Starts
for q in questions:
    question, optA, optB, optC, optD, correct = q

    display_question(question, optA, optB, optC, optD)

    user_answer = get_answer()

    if user_answer == correct:
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect!")
        wrong_answers.append(
            (question, user_answer, correct)
        )

# Result Calculation
total_questions = len(questions)
percentage = (score / total_questions) * 100
grade = calculate_grade(percentage)

# Display Report
show_report(
    student_name,
    roll_no,
    score,
    total_questions,
    percentage,
    grade
)

# Wrong Answer Review
show_wrong_answers(wrong_answers)

print("\nThank You for taking the Quiz!")