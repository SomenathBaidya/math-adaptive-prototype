from puzzle_generator import generate_puzzle
from tracker import Tracker
from adaptive_engine import change_level

# Get user details
name = input("Enter your name: ")
level = input("Choose difficulty (Easy / Medium / Hard): ")

tracker = Tracker()

# Ask 5 questions
for i in range(5):
    print("\nCurrent Difficulty:", level)

    question, answer = generate_puzzle(level)
    user_answer = int(input(question + " = "))

    if user_answer == answer:
        print("Correct!")
        tracker.update(True)
    else:
        print("Wrong! Correct answer is:", answer)
        tracker.update(False)

    # Update difficulty based on performance
    level = change_level(level, tracker.accuracy())

# Session summary
print("\n--- Session Summary ---")
print("Accuracy:", tracker.accuracy() * 100, "%")
print("Recommended Next Level:", level)
