from sqlalchemy.exc import IntegrityError

from .session import get_session
from ..exceptions import DuplicateEmailError
from ..models import User


def get_user_by_id(user_id: int) -> User | None:
    with get_session() as session:
        return session.query(User).filter(User.id == user_id).first()


def get_user_by_email(email: str) -> User | None:
    with get_session() as session:
        return session.query(User).filter(User.email == email).first()


def create_user(name: str, email: str, hashed_password: str) -> User:
    try:
        with get_session() as session:
            user = User(name=name, email=email, password=hashed_password)
            session.add(user)
            return user
    except IntegrityError:
        raise DuplicateEmailError(f"Email already registered: {email}")