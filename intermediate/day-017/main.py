from data import question_data
from question_model import Question
from quiz_brain import QuizBrain

list_of_questions = [Question(question["text"], question["answer"]) for question in question_data]
print(list_of_questions)

quiz = QuizBrain(list_of_questions)

while quiz.still_has_questions():
    quiz.check_answer(quiz.ask_question())
    quiz.next_question()