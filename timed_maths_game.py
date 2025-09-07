import random
import time

MIN_operand, MAX_operand = 3, 20
operators = ["+", "-", "*"]

def q_generator():
    left = random.randrange(MIN_operand, MAX_operand)
    right = random.randrange(MIN_operand, MAX_operand)
    op = random.choice(operators)
    exp = f"{left} {op} {right}"
    correct = eval(exp)
    return exp, correct

wrong = 0
total_questions = 10

input("Press Enter to start!")
print("----------------------")
start_time = time.time()

for i in range(total_questions):
    question, answer = q_generator()
    user_input = input(f"Problem {i+1}: {question} = ")
    
    if user_input == str(answer):
        print("✅ Correct!")
    else:
        print(f"❌ Wrong! The correct answer was {answer}")
        wrong += 1

end_time = time.time()
total_time = round(end_time - start_time, 2)
accuracy = round(100 * ((total_questions - wrong) / total_questions))

print("----------------------")
print(f"Nice work! You finished in {total_time} seconds with an accuracy of {accuracy}%")
