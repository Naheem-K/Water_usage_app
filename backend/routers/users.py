from fastapi import FastAPI, Form, Depends
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models import User
from passlib.context import CryptContext

app = FastAPI()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
MAX_BCRYPT_LENGTH = 72

def hash_password(password: str) -> str:
    return pwd_context.hash(password[:MAX_BCRYPT_LENGTH])

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password[:MAX_BCRYPT_LENGTH], hashed)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Add new user
@app.post("/users/add")
async def add_user(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    hashed_password = hash_password(password)
    user = User(username=username, password_hash=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": f"User {username} created successfully!"}

# Login user
@app.post("/login")
async def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(password, user.password_hash):
        return {"error": "Invalid credentials"}
    return {"message": f"Welcome {username}!"}
