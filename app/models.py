from pydantic import BaseModel
from typing import List, Optional

class Repository(BaseModel):
    id: int
    name: str
    full_name: str
    description: Optional[str] = None
    html_url: str
    stargazers_count: int = 0
    language: Optional[str] = None
    updated_at: str
    owner: dict  # Simplified owner info

class IssueRequest(BaseModel):
    title: str
    body: Optional[str] = None

class IssueResponse(BaseModel):
    id: int
    number: int
    title: str
    body: Optional[str] = None
    state: str
    html_url: str
    user: dict  # Creator info
    created_at: str

class CommitResponse(BaseModel):
    sha: str
    message: str
    author_name: str
    date: str

class PullRequestRequest(BaseModel):
    title: str
    head: str
    base: str
    body: Optional[str] = None

class PullRequestResponse(BaseModel):
    id: int
    number: int
    title: str
    state: str
    html_url: str
    user: dict
    created_at: str

class UserProfile(BaseModel):
    login: str
    avatar_url: str
    name: Optional[str] = None
    bio: Optional[str] = None
    public_repos: int
    followers: int

class ErrorResponse(BaseModel):
    detail: str
