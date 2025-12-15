quiz = [
    {
        "question": "What is the capital of India?",
        "options": ["Delhi", "Mumbai", "Chennai", "Kolkata"],
        "answer": "Delhi"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["Python", "HTML", "C", "Java"],
        "answer": "HTML"
    }
]
score = 0

for q in quiz:
    print("\n" + q["question"])
    for i, option in enumerate(q["options"], start=1):
        print(i, ".", option)

    user_ans = int(input("Enter option number: "))

    if q["options"][user_ans - 1] == q["answer"]:
        print("✅ Correct Answer")
        score += 1
    else:
        print(" Wrong Answer")

print("\n Your Final Score:", score)
print("Total Questions:", len(quiz))