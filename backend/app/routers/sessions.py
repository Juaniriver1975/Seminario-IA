from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from sqlalchemy.ext.asyncio import AsyncEngine
from app.core.database import get_session_db, get_analytic_db
from app.schemas.session import ChatSessionRead, ChatSessionCreate, ChatSessionWithMessages, ChatMessageCreate, ChatMessageRead
from app.services import session as session_service
from app.services import agent as agent_service

router = APIRouter()

@router.post("/", response_model=ChatSessionRead, status_code=status.HTTP_201_CREATED)
def create_session(session_in: ChatSessionCreate, db: Session = Depends(get_session_db)):
    return session_service.create_session(db=db, session_in=session_in)

@router.get("/", response_model=List[ChatSessionRead])
def list_sessions(db: Session = Depends(get_session_db)):
    return session_service.get_sessions(db=db)

@router.get("/{session_id}", response_model=ChatSessionWithMessages)
def get_session(session_id: int, db: Session = Depends(get_session_db)):
    session = session_service.get_session(db=db, session_id=session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_session(session_id: int, db: Session = Depends(get_session_db)):
    success = session_service.delete_session(db=db, session_id=session_id)
    if not success:
        raise HTTPException(status_code=404, detail="Session not found")
    return None

@router.post("/{session_id}/chat", response_model=ChatMessageRead)
async def chat_with_agent(
    *,
    db: Session = Depends(get_session_db),
    analytic_db: AsyncEngine = Depends(get_analytic_db),
    session_id: int,
    message_in: ChatMessageCreate
):
    # 1. Verify session exists
    db_session = session_service.get_session(db=db, session_id=session_id)
    if not db_session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # 2. Prepare history (all messages before the current one)
    from pydantic_ai.messages import ModelRequest, ModelResponse, UserPromptPart, TextPart
    history = []
    
    for msg in db_session.messages:
        if msg.role == "user":
            history.append(ModelRequest(parts=[UserPromptPart(content=msg.content)]))
        else:
            history.append(ModelResponse(parts=[TextPart(content=msg.content)]))

    # 3. Save user message to SQLite
    session_service.create_message(db=db, session_id=session_id, message_in=message_in)
    
    try:
        # 4. Run the AI Agent with history
        print(f"Calling agent for session {session_id} with prompt: {message_in.content[:50]}...")
        agent_response = await agent_service.run_automotive_agent(
            user_prompt=message_in.content,
            engine=analytic_db,
            history=history
        )
        print(f"Agent response received: {agent_response[:50]}...")
        
        # 5. Save assistant response to SQLite
        assistant_message_in = ChatMessageCreate(role="assistant", content=agent_response)
        db_assistant_message = session_service.create_message(
            db=db, 
            session_id=session_id, 
            message_in=assistant_message_in
        )
        
        return db_assistant_message
        
    except Exception as e:
        import traceback
        with open("error_log.txt", "a") as f:
            f.write(f"\n--- ERROR AT {datetime.now()} ---\n")
            traceback.print_exc(file=f)
        # Save error message to history so user knows what happened
        error_content = f"Error processing your request: {str(e)}"
        assistant_message_in = ChatMessageCreate(role="assistant", content=error_content)
        session_service.create_message(db=db, session_id=session_id, message_in=assistant_message_in)
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_content
        )
