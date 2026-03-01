from typing import Optional, List, Dict
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship, Column, JSON
from enum import Enum

class ProjectFormat(str, Enum):
    SINGLE_VIDEO = "single_video"
    PLAYLIST = "playlist"

class ProjectStatus(str, Enum):
    PENDING = "pending"
    ANALYZING = "analyzing"
    AWAITING_CONFIRMATION = "awaiting_confirmation"
    SCRIPTING = "scripting"
    GENERATING_MEDIA = "generating_media"
    COMPOSING = "composing"
    COMPLETED = "completed"
    FAILED = "failed"

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    is_active: bool = Field(default=True)
    projects: List["Project"] = Relationship(back_populates="user")

class Project(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    topic: str
    input_language: str = Field(default="en")
    canonical_language: str = Field(default="en")
    output_audio_languages: List[str] = Field(default_factory=list, sa_column=Column(JSON))
    subtitle_languages: List[str] = Field(default_factory=list, sa_column=Column(JSON))
    format: ProjectFormat = Field(default=ProjectFormat.SINGLE_VIDEO)
    status: ProjectStatus = Field(default=ProjectStatus.PENDING)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    user: User = Relationship(back_populates="projects")
    videos: List["Video"] = Relationship(back_populates="project")

class Video(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    project_id: int = Field(foreign_key="project.id")
    title: str
    order: int = Field(default=0)
    script_json: Optional[Dict] = Field(default=None, sa_column=Column(JSON))
    status: ProjectStatus = Field(default=ProjectStatus.PENDING)
    
    project: Project = Relationship(back_populates="videos")
    assets: List["Asset"] = Relationship(back_populates="video")

class AssetType(str, Enum):
    AUDIO = "audio"
    VISUAL = "visual"
    VIDEO = "video"
    SUBTITLE = "subtitle"

class Asset(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    video_id: int = Field(foreign_key="video.id")
    type: AssetType
    language: str
    s3_key: str
    url_expiry: Optional[datetime] = None
    
    video: Video = Relationship(back_populates="assets")
