from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from app.core.db import get_session
from app.models.models import Project, ProjectStatus

from app.tasks.tasks import analyze_project_topic

router = APIRouter()

@router.post("/", response_model=Project)
def create_project(topic: str, session: Session = Depends(get_session)):
    new_project = Project(user_id=1, topic=topic, status=ProjectStatus.PENDING)
    session.add(new_project)
    session.commit()
    session.refresh(new_project)
    
    # Trigger AI analysis task
    analyze_project_topic.delay(new_project.id)
    
    return new_project

@router.get("/", response_model=List[Project])
def list_projects(session: Session = Depends(get_session)):
    return session.exec(select(Project)).all()

@router.get("/{project_id}", response_model=Project)
def get_project(project_id: int, session: Session = Depends(get_session)):
    project = session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.delete("/{project_id}")
def delete_project(project_id: int, session: Session = Depends(get_session)):
    project = session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    session.delete(project)
    session.commit()
    return {"status": "success"}
