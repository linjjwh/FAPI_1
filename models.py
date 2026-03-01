import re
from pydantic import BaseModel, Field, field_validator

class User(BaseModel): # для 1.4
    name: str
    id: int

class UserWithAge(BaseModel): # для 1.5
    name: str
    age: int

class Feedback(BaseModel): # для 2.1
    name: str
    message: str

class FeedbackValidated(BaseModel): # для 2.2
    name: str = Field(..., min_length=2, max_length=50, 
        description="Имя пользователя, от 2 до 50 символов")
    message: str = Field(..., min_length=10, max_length=500, 
        description="Сообщение, от 10 до 500 символов")
    
    @field_validator("message")
    @classmethod
    def check_forbidden_words(cls, v: str) -> str:
        forbidden_words = ["кринж", "рофл", "вайб"]
        v_lower = v.lower()

        for word in forbidden_words:
            # \b - граница слова 
            # word - основа
            # [а-я]* - любые буквы после (окончания)
            # \b - снова граница слова

            pattern = r'\b' + re.escape(word) + r'[а-я]*\b'
            if re.search(pattern, v_lower):
                raise ValueError("Использование недопустимых слов")
        return v