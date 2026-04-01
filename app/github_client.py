import httpx
from typing import List, Optional
from fastapi import HTTPException
from app.config import settings
from app.models import (
    Repository, IssueRequest, IssueResponse, 
    CommitResponse, PullRequestRequest, PullRequestResponse, 
    UserProfile
)

class GitHubClient:
    def __init__(self, token: str):
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github.v3+json"
        }
        self.base_url = settings.GITHUB_API_URL

    def _handle_error(self, response: httpx.Response):
        try:
            error_data = response.json()
            if isinstance(error_data, dict):
                error_msg = error_data.get("message", "An unknown error occurred with GitHub API")
                # Include additional errors if available
                if "errors" in error_data:
                    error_msg += f" Details: {error_data['errors']}"
            else:
                error_msg = str(error_data)
        except:
            error_msg = f"GitHub API error (Status: {response.status_code})"
            
        raise HTTPException(status_code=response.status_code, detail=error_msg)

    async def _safe_request(self, func, *args, **kwargs):
        """Wrapper for httpx requests with error handling."""
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await func(client, *args, **kwargs)
                if response.status_code >= 400:
                    self._handle_error(response)
                return response
        except httpx.ConnectError:
            raise HTTPException(status_code=503, detail="Could not connect to GitHub API.")
        except httpx.TimeoutException:
            raise HTTPException(status_code=504, detail="GitHub API request timed out.")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

    async def fetch_user_profile(self) -> UserProfile:
        response = await self._safe_request(lambda c: c.get(f"{self.base_url}/user", headers=self.headers))
        return UserProfile(**response.json())

    async def fetch_user_repositories(self) -> List[Repository]:
        response = await self._safe_request(lambda c: c.get(f"{self.base_url}/user/repos", headers=self.headers, params={"sort": "updated", "per_page": 30}))
        repos_data = response.json()
        return [Repository(**repo) for repo in repos_data]

    async def fetch_repository_issues(self, owner: str, repo: str) -> List[IssueResponse]:
        response = await self._safe_request(lambda c: c.get(f"{self.base_url}/repos/{owner}/{repo}/issues", headers=self.headers, params={"per_page": 30}))
        issues_data = response.json()
        return [IssueResponse(**issue) for issue in issues_data if isinstance(issue, dict) and "pull_request" not in issue]

    async def create_issue(self, owner: str, repo: str, issue: IssueRequest) -> IssueResponse:
        response = await self._safe_request(lambda c: c.post(
            f"{self.base_url}/repos/{owner}/{repo}/issues",
            headers=self.headers,
            json=issue.model_dump(exclude_none=True)
        ))
        return IssueResponse(**response.json())

    async def fetch_commits(self, owner: str, repo: str) -> List[CommitResponse]:
        response = await self._safe_request(lambda c: c.get(f"{self.base_url}/repos/{owner}/{repo}/commits", headers=self.headers, params={"per_page": 20}))
        commits_data = response.json()
        result = []
        for item in commits_data:
            result.append(CommitResponse(
                sha=item["sha"],
                message=item["commit"]["message"],
                author_name=item["commit"]["author"]["name"],
                date=item["commit"]["author"]["date"]
            ))
        return result

    async def create_pull_request(self, owner: str, repo: str, pr: PullRequestRequest) -> PullRequestResponse:
        response = await self._safe_request(lambda c: c.post(
            f"{self.base_url}/repos/{owner}/{repo}/pulls",
            headers=self.headers,
            json=pr.model_dump(exclude_none=True)
        ))
        return PullRequestResponse(**response.json())
