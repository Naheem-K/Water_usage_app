from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from passlib.context import CryptContext


DATABASE_URL = "postgresql://water_app:25412@localhost:5432/water_usages"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

# Password hashing setup
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
MAX_BCRYPT_LENGTH = 72  # bcrypt max length
from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")



def hash_password(password: str) -> str:
    """Safely hash password with bcrypt limit."""
    return pwd_context.hash(password[:MAX_BCRYPT_LENGTH])


def verify_password(password: str, hashed: str) -> bool:
    """Verify password with bcrypt limit."""
    return pwd_context.verify(password[:MAX_BCRYPT_LENGTH], hashed)


# DB dependency (import in main.py)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
