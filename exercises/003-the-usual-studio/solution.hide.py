# The numbers of the 4 lines that need something that isn't declared
IMPLICIT = [2, 3, 5, 7]

# For each line, the question that the skill should ask: {1: "...?"}
QUESTIONS = {
    2: "Which studio do you want to book?",
    3: "Which day and at what time do you record?",
    5: "Who is the technician of this episode?",
    7: "Who has to know about the booking, and how do we tell them?",
}

print(f"{len(IMPLICIT)} lines with implicit inputs")
print(f"{len(QUESTIONS)} questions")
