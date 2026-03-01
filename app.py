from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
from models import User, UserWithAge, Feedback, FeedbackValidated

my_app = FastAPI()


# Создаём экземпляр пользователя (1.4)
user_profile = User(name="Алина Борзова", id=1)

# Создаём хранилище для отзывов (2.1)
feedback_db: List[Feedback] = []

# Ещё одно хранилище, чтобы не смешивать отзывы (2.2)
feedback_validated_db: List[FeedbackValidated] = []



@my_app.get("/hello") # 1.1
async def read_root():
    return {"message": "Авторелоад действительно работает"}


@my_app.get("/") # 1.2
async def read_hello():
    return FileResponse("index.html")


# Pydantic модель для тела запроса (1.3)
class CalculateRequest(BaseModel):
    num1: float
    num2:float

@my_app.post("/calculate") # 1.3
async def calculate_sum(numbers: CalculateRequest):
    result = numbers.num1 + numbers.num2
    return {"result": result}


@my_app.get("/users") # 1.4
async def get_user():
    return user_profile


@my_app.post("/user") # 1.5
async def check_user_age(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }


@my_app.post("/feedback") # 2.1
async def create_feedback(feedback: Feedback):
    feedback_db.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}


@my_app.post("/feedback_validated") # 2.2
async def create_feedback_validated(feedback: FeedbackValidated):
    feedback_validated_db.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}