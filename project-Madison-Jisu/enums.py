from enum import Enum

class Level(str, Enum):
    beginner = 'beginner'
    intermediate = 'intermediate'
    advanced = 'advanced'

class QuizType(str, Enum):
    synonym = 'synonym'
    fill_in_the_blank = 'fill_in_the_blank'
    definition = 'definition'