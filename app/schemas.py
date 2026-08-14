from enum import Enum
from pydantic import BaseModel , Field
from typing import Optional

class IssueStatus(str , Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class  IssuePriority(str , Enum ):
    low = "low"
    medium = "medium"
    high = "high"

class IssueCreate(BaseModel):
    title: str = Field(min_length= 4 , max_length= 100)
    description : str = Field(min_length= 5 , max_length= 200)
    priority : IssuePriority = IssuePriority.medium

class IssueUpdate(BaseModel):
    title : Optional[str] = Field(default=None)
    description : Optional[str] = Field (default=None )
    priority : Optional[IssuePriority] = None
    status : Optional[IssueStatus] = None

class IssueOut(BaseModel):
    id : str
    title : str
    description : str
    priority : IssuePriority
    status : IssueStatus


