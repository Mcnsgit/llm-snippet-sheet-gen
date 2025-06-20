# Detailed Documentation & Development Plan

This document provides a detailed overview of the current application architecture and a plan for future development. It is based on an analysis of the existing codebase and is intended to be a living document that guides the project's evolution.

## 1. Current Architecture

The application is a full-stack solution designed to help developers find and generate code snippets. It consists of a React frontend and a Flask backend.

### Frontend (`vite-project/`)

The frontend is a modern React application built with Vite.

* **Framework:** React 19 with Vite.
* **Key Components:**
  * `App.jsx`: The main component that manages application state, including loading, errors, and data fetching.
  * `InputPanel.jsx`: A tabbed component allowing users to switch between "Generate" and "Search" modes.
  * `CheatSheet.jsx`: Displays a collection of snippets, either from a search result or a generated cheat sheet.
  * `CodeSnippet.jsx`: Renders an individual code snippet with its metadata (language, tags, notes).
* **Functionality:**
  * **Dual-Mode Operation:**
        1. **Search Mode:** Users can search for existing code snippets stored in the local database.
        2. **Generate Mode:** Users can submit a natural language query to generate a new code snippet.
  * **API Interaction:** Communicates with the backend server running at `http://localhost:5002`.
  * **Exporting:** Provides functionality to export cheat sheets to PDF, Markdown, and HTML.

### Backend (`backend/`)

The backend is a Flask application that serves a RESTful API and handles the core business logic.

* **Framework:** Flask.
* **Database:** SQLite, managed via SQLAlchemy. This is a key difference from the `architecture_plan.md`, which proposed Firebase/Firestore.
* **Models (`backend/models/`):**
  * `CodeSnippet`: SQLAlchemy model for individual code snippets.
  * `CheatSheet`: SQLAlchemy model for generated collections of snippets.
  * `User`: A basic user model, currently not fully integrated into the main application flow.
* **Core Functionality:**
  * **Snippet Search (`/api/snippets/search`):** A sophisticated search endpoint that queries the SQLite database based on language, library, use case, and tags.
  * **Snippet Generation (`/api/generate`):** Implemented as a Retrieval-Augmented Generation (RAG) pipeline:
        1. **Retrieve:** It searches through locally stored documentation (downloaded via `doc_collector.py`) to find context relevant to the user's query.
        2. **Augment:** It creates a prompt for a large language model, augmented with the retrieved documentation.
        3. **Generate:** It simulates a call to a generative AI model to produce a code snippet.
* **Data Ingestion (`backend/utils/doc_collector.py`):** A utility script to download documentation from a DevDocs mirror. This content is crucial for the RAG pipeline's retrieval step.

## 2. Development Plan

This section outlines a strategic plan for enhancing and maturing the application.

### Phase 1: Solidify the Foundation

* **Task 1: Replace Simulated AI with a Real Service.**
  * **Description:** The current `call_generative_ai_model` function is a placeholder. This task involves integrating a real generative AI service (e.g., OpenAI's GPT, Google's Gemini, or a locally-hosted model).
  * **Implementation:**
    * Store API keys securely (e.g., using environment variables and a `.env` file).
    * Install the necessary Python client library (e.g., `openai`).
    * Modify the function in `backend/routes/generate.py` to make a real API call.

* **Task 2: Enhance the Search Functionality.**
  * **Description:** The current RAG pipeline uses a simple text search. To improve retrieval accuracy, we should implement a more robust search index.
  * **Implementation:**
    * Integrate a full-text search library like Whoosh or use a vector database (e.g., ChromaDB, FAISS) for semantic search over the documentation.
    * Update the `search_local_docs` function to use the new search index.

### Phase 2: From Local to Production

* **Task 3: Adopt PostgreSQL.**
  * **Description:** SQLite is excellent for development but not ideal for production. We will use PostgreSQL, which is robust and production-ready.
  * **Provider:** **Supabase** will be the chosen PostgreSQL provider due to its generous free tier and valuable built-in features like Authentication.
  * **Implementation:**
    * Add `psycopg2-binary` to `requirements.txt`.
    * Modify the `SQLALCHEMY_DATABASE_URI` in `main.py` to read from an environment variable (e.g., `os.environ.get('DATABASE_URL')`).
    * Obtain the database connection string from a Supabase project.

* **Task 4: Prepare for Heroku Deployment.**
  * **Description:** To deploy to Heroku, we need to provide instructions on how to run the application. This is done via a `Procfile`.
  * **Implementation:**
    * Create a `Procfile` in the root directory. It will contain the command to run the Flask web server using a production-grade server like Gunicorn.
    * Add `gunicorn` to the `requirements.txt` file.
    * Ensure the `vite-project` is built and the `dist` directory is present and not in `.gitignore`, as Flask will serve these files.

* **Task 5: Deploy the Application to Heroku & Supabase.**
  * **Description:** Deploy the full application using the chosen Heroku + Supabase architecture.
  * **Implementation:**
    * **Database Setup (Supabase):**
        1. Create a new project on Supabase.
        2. Navigate to the database settings and copy the URI (the connection string).
    * **Application Deployment (Heroku):**
        1. Create a new application on Heroku.
        2. In the Heroku app's "Settings" tab, go to "Config Vars" and add a new var:
           * **Key:** `DATABASE_URL`
           * **Value:** Paste the connection string from Supabase.
        3. Add the Python and Node.js buildpacks to the Heroku app so it can install both `requirements.txt` and build the Vite project.
        4. Deploy the code to Heroku using `git push heroku main`. Heroku will automatically detect the `Procfile` and start the web server.

### Phase 3: Feature Expansion & User Experience

* **Task 6: Implement User Authentication (via Supabase).**
  * **Description:** Fully integrate the `User` model to allow users to sign up and log in. We will leverage Supabase's built-in authentication to accelerate this process.
  * **Implementation:**
    * Use the `supabase-py` library in the Flask backend to handle user registration and login logic.
    * The frontend will interact with the Flask backend, which acts as a secure intermediary to Supabase Auth.
    * Protect relevant API endpoints to require authentication.

* **Task 7: Enhance Frontend Interactivity.**
  * **Description:** Improve the user experience on the frontend.
  * **Implementation:**
    * Add syntax highlighting to code blocks (e.g., using `react-syntax-highlighter`).
    * Implement a "copy to clipboard" button for individual code blocks.
    * Show more detailed feedback during loading and generation steps.

* **Task 8: Expand Documentation and Testing.**
  * **Description:** Ensure the project is well-documented and robust.
  * **Implementation:**
    * Add unit tests for the backend API endpoints.
    * Add component tests for the React frontend.
    * Create a `CONTRIBUTING.md` file to guide future contributors.
