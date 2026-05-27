from typing import List, Optional
from sqlmodel import Session, select
from app.models.session import ChatSession, ChatMessage
from app.schemas.session import ChatSessionCreate, ChatMessageCreate

def create_session(db: Session, session_in: ChatSessionCreate) -> ChatSession:
    db_session = ChatSession(title=session_in.title)
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session

def get_sessions(db: Session, skip: int = 0, limit: int = 100) -> List[ChatSession]:
    statement = select(ChatSession).offset(skip).limit(limit).order_by(ChatSession.created_at.desc())
    return db.exec(statement).all()

def get_session(db: Session, session_id: int) -> Optional[ChatSession]:
    return db.get(ChatSession, session_id)

def delete_session(db: Session, session_id: int) -> bool:
    db_session = db.get(ChatSession, session_id)
    if not db_session:
        return False
    db.delete(db_session)
    db.commit()
    return True

def create_message(db: Session, session_id: int, message_in: ChatMessageCreate) -> ChatMessage:
    db_message = ChatMessage(
        session_id=session_id,
        role=message_in.role,
        content=message_in.content
    )
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message
