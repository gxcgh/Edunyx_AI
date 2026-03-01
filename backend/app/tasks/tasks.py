from app.tasks.celery_app import celery_app
from app.services.ai.orchestrator import ai_orchestrator
from app.core.db import engine
from app.models.models import Project, ProjectStatus, Video
from sqlmodel import Session, select
import asyncio

@celery_app.task(name="app.tasks.tasks.analyze_project_topic")
def analyze_project_topic(project_id: int):
    with Session(engine) as session:
        project = session.get(Project, project_id)
        if not project:
            return "Project not found"
        
        project.status = ProjectStatus.ANALYZING
        session.add(project)
        session.commit()

        # Run async AI analysis in sync celery task
        loop = asyncio.get_event_loop()
        analysis = loop.run_until_complete(ai_orchestrator.analyze_topic(project.topic, project.input_language))

        project.format = analysis["format"]
        project.status = ProjectStatus.AWAITING_CONFIRMATION
        
        # Create Video entries from outline
        for i, item in enumerate(analysis["outline"]):
            video = Video(
                project_id=project.id,
                title=item["title"],
                order=i,
                status=ProjectStatus.PENDING
            )
            session.add(video)
        
        session.add(project)
        session.commit()
    return f"Project {project_id} analyzed"

@celery_app.task(name="app.tasks.tasks.generate_video_script")
def generate_video_script(video_id: int):
    with Session(engine) as session:
        video = session.get(Video, video_id)
        if not video:
            return "Video not found"
        
        video.status = ProjectStatus.SCRIPTING
        session.add(video)
        session.commit()

        project = video.project
        loop = asyncio.get_event_loop()
        script = loop.run_until_complete(ai_orchestrator.generate_script(video.title, project.canonical_language))

        video.script_json = script
        video.status = ProjectStatus.GENERATING_MEDIA
        session.add(video)
        session.commit()
    return f"Script for video {video_id} generated"
