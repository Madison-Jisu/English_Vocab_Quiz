from pydantic import BaseModel
from typing import List
from enums import Level, QuizType

class StartQuizRequest(BaseModel):
    username: str
    level: Level # 'beginner', 'intermediate', 'advanced'
    quiz_type: QuizType # 'synonym', 'fill_in_the_blank', 'definition'

class QuestionResponse(BaseModel):
    # Represents one multiple choice question
    id: int
    question: str
    choices: List[str]

class SubmitAnswerRequest(BaseModel):
    quiz_id: str
    answers: List[str]

class QuizResult(BaseModel):
    score: int
    total: int
    feedback: List[str]


# feedback --> format of the feedback changed depending on the quiz type
# For synonym quizzes, provide the correct answer and its definition.
# For fill-in-the-blank quizzes, provide the correct word and its usage in a sentence.
# For definition quizzes, provide the word and its definition.
# 