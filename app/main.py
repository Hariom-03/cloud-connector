from fastapi import FastAPI, Depends, Header, HTTPException
from fastapi.responses import RedirectResponse, JSONResponse
from typing import List, Optional
from app.github_client import GitHubClient
from app.models import (
    Repository, IssueRequest, IssueResponse, 
    CommitResponse, PullRequestRequest, PullRequestResponse, 
    ErrorResponse, UserProfile
)
from app.config import settings
import os
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="GitHub Cloud Connector",
    description="A simple connector to GitHub using FastAPI for resource management.",
    version="1.0.0"
)

# Global Exception Handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unhandled error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Something went wrong on our end. Please try again later."}
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )

# Dependency for authenticating with GitHub token
def get_github_client(x_github_token: Optional[str] = Header(None)) -> GitHubClient:
    token = x_github_token or settings.GITHUB_TOKEN
    
    if not token or token == "your_default_github_token_here":
        raise HTTPException(
            status_code=401, 
            detail="GitHub token is required. Use the X-GitHub-Token header or configure it in the .env file."
        )
    
    return GitHubClient(token)

@app.get("/user", response_model=UserProfile, tags=["User"])
async def get_user(github_client: GitHubClient = Depends(get_github_client)):
    """Fetch profile information for the authenticated user."""
    return await github_client.fetch_user_profile()

@app.get("/", tags=["HealthCheck"])
async def root():
    """Redirect to the interactive API documentation."""
    return RedirectResponse(url="/docs")

@app.get("/repos", response_model=List[Repository], tags=["Repositories"])
async def list_repositories(github_client: GitHubClient = Depends(get_github_client)):
    """Fetch repositories for the authenticated user."""
    return await github_client.fetch_user_repositories()

@app.get("/repos/{owner}/{repo}/issues", response_model=List[IssueResponse], tags=["Issues"])
async def list_issues(owner: str, repo: str, github_client: GitHubClient = Depends(get_github_client)):
    """List issues from a specific repository."""
    return await github_client.fetch_repository_issues(owner, repo)

@app.post("/repos/{owner}/{repo}/issues", response_model=IssueResponse, status_code=201, tags=["Issues"])
async def create_issue(owner: str, repo: str, issue: IssueRequest, github_client: GitHubClient = Depends(get_github_client)):
    """Create a new issue in a specific repository."""
    return await github_client.create_issue(owner, repo, issue)

@app.get("/repos/{owner}/{repo}/commits", response_model=List[CommitResponse], tags=["Commits"])
async def list_commits(owner: str, repo: str, github_client: GitHubClient = Depends(get_github_client)):
    """Fetch commits from a specific repository."""
    return await github_client.fetch_commits(owner, repo)

@app.post("/repos/{owner}/{repo}/pulls", response_model=PullRequestResponse, status_code=201, tags=["Pull Requests"])
async def create_pull_request(owner: str, repo: str, pr: PullRequestRequest, github_client: GitHubClient = Depends(get_github_client)):
    """Create a new pull request in a repository."""
    return await github_client.create_pull_request(owner, repo, pr)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
