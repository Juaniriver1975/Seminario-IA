from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class ChatMessageBase(SQLModel):
    role: str
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ChatMessage(ChatMessageBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    session_id: int = Field(foreign_key="chatsession.id", ondelete="CASCADE")
    
    session: "ChatSession" = Relationship(back_populates="messages")

class ChatSessionBase(SQLModel):
    title: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ChatSession(ChatSessionBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    
    messages: List[ChatMessage] = Relationship(
        back_populates="session", 
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )
