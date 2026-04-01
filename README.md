# 🌌 GitHub Cloud Connector

A robust cloud connector to GitHub built with **FastAPI**. This project demonstrates secure API integration, modular backend architecture, and a structured RESTful interface.

## 🚀 Features

-   **REST API Interface**: Programmatic access to GitHub resources.
-   **User Profile Fetching**: Real-time retrieval of authenticated user details.
-   **Resource Management**:
    -   **Fetch Repositories**: List all repositories (public & private) with metadata.
    -   **Manage Issues**: List and create issues in any repository.
    -   **Fetch Commits**: Retrieve latest commits for specific projects.
    -   **Create Pull Request**: Automated PR creation (Bonus requirement met).
-   **Secure Authentication**: Supports Personal Access Token (PAT) via environment variables or custom request headers (`X-GitHub-Token`).

## 🛠️ Tech Stack

-   **Backend**: Python 3.9+ / FastAPI
-   **Async HTTP**: `httpx` for non-blocking API calls.
-   **Data Validation**: `pydantic` for strict type safety and validation.

## 📦 Setup Instructions

1.  **Clone the repository**:
    ```bash
    git clone <repo-url>
    cd cloud-connector
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # Windows
    source venv/bin/activate  # Linux/Mac
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure environment variables**:
    Create a `.env` file based on `.env.example`:
    ```bash
    cp .env.example .env
    ```
    Add your [GitHub Personal Access Token](https://github.com/settings/tokens) to `GITHUB_TOKEN`.

## 🖥️ Running the Project

Start the FastAPI server:
```bash
python run.py
```

-   **API Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs) (✨ Recommended for testing)
-   **Health Check**: [http://localhost:8000/](http://localhost:8000/)

## 📡 Postman Collection

A Postman collection is included in the root of the project: `github_cloud_connector.postman_collection.json`.

1.  Open Postman and click **Import**.
2.  Select the `github_cloud_connector.postman_collection.json` file.
3.  Set the `githubToken` collection variable or use the `X-GitHub-Token` header.

## 📡 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/user` | Fetch authenticated user profile |
| `GET` | `/repos` | List repositories for the user |
| `GET` | `/repos/{owner}/{repo}/issues` | List issues in a repository |
| `POST` | `/repos/{owner}/{repo}/issues` | Create a new issue |
| `GET` | `/repos/{owner}/{repo}/commits` | Fetch recent commits |
| `POST` | `/repos/{owner}/{repo}/pulls` | Create a pull request (Bonus) |

---
*Built with ❤️ for the Back-end Assignment.*
