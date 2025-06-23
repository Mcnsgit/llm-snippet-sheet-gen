# Cheat Sheet Generator

This project is a full-stack application designed to automatically generate programming "cheat sheets" and code snippets using a LLM. It features a React frontend for user interaction and a Python FastAPI backend that orchestrates data ingestion, AI-powered generation, and search.

## Core Features

- **AI-Powered Snippet Generation**: Leverages the Anthropic Claude API to generate high-quality code snippets from documentation.
- **Batch Processing**: Uses the Anthropic Batch API to reliably process hundreds of documents without being rate-limited.
- **Documentation Ingestion**: Includes scripts to download and process documentation from various sources to be used as context for the AI.
- **Snippet Search**: A backend API to search and filter the generated snippets by language, library, and tags.
- **Modern Frontend**: A responsive React application for viewing, searching, and interacting with code snippets, complete with syntax highlighting and a copy-to-clipboard feature.

## Tech Stack

| Area      | Technology                                           |
| :-------- | :--------------------------------------------------- |
| **Frontend**  | React (with Vite), JavaScript, CSS                   |
| **Backend**   | Python, FastAPI                                      |
| **Database**  | SQLAlchemy with SQLite                               |
| **AI Model**  | Anthropic Claude 3.5 Sonnet (via `anthropic` SDK)    |
| **Styling**   | `react-syntax-highlighter` for code blocks           |

## Architecture

The application is composed of three main parts:

1. **Frontend (`vite-project/`)**: A single-page application built with React that provides the user interface. It communicates with the backend via a REST API. A Vite proxy is used in development to forward `/api` requests to the backend server.
2. **Backend (`backend/`)**: A FastAPI server that exposes API endpoints for searching snippets. It also contains the core logic for the data pipelines.
3. **Data & Generation Pipeline**: A set of offline Python scripts responsible for:
    - **`ingest_docs.py`**: Downloading raw documentation into the `downloaded_docs` directory.
    - **`generate_snippets_from_docs.py`**: Reading the ingested docs, preparing prompts, submitting a job to the Anthropic Batch API, and storing the results in the SQLite database.

## Local Development Setup

To run this project locally, you will need Python 3.10+, Node.js, and an Anthropic API key.

### 1. Backend Setup

First, set up and run the FastAPI backend server.

```bash
# 1. Navigate to the project root
cd cheat-sheet-gen

# 2. Create a virtual environment and install Python dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt

# 3. Set up your environment variables
# Create a .env file in the root directory 

# Add your Anthropic API key to the .env file
# ANTHROPIC_API_KEY="sk-ant-..."

# 4. Initialize the database
# This script creates the database schema based on the SQLAlchemy models.
python3 -m backend.create_db

# 5. Run the backend server
uvicorn backend.main:app --reload
```

The backend server will be running at `http://127.0.0.1:8000`.

### 2. Frontend Setup

In a separate terminal, set up and run the React frontend.

```bash
# 1. Navigate to the frontend directory
cd vite-project

# 2. Install Node.js dependencies
npm install

# 3. Run the frontend development server
npm run dev
```

The frontend will be available at `http://localhost:5173`. The Vite proxy is already configured in `vite.config.js` to route API requests to the backend.

## Data Pipelines

The application relies on offline scripts to populate its database.

### Ingesting Documentation

To add new documentation for a library (e.g., "React"):

```bash
python3 -m backend.ingest_docs --source "React"
```

This will download the documentation into the `downloaded_docs/` directory.

### Generating Snippets

Once documentation is ingested, you can generate snippets from it using the batch processing script.

```bash
# Generate up to 500 snippets for the "React" library
python3 -m backend.generate_snippets_from_docs --language "React" --limit 500
```

This script will create a batch job on the Anthropic API and poll for its completion, which may take several minutes. The generated snippets will be saved to the database.
