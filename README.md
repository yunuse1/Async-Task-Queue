# Async Task Queue API

A lightweight, asynchronous task queue API built with [FastAPI](https://fastapi.tiangolo.com/). This project demonstrates how to handle long-running operations in the background without blocking the main thread, simulating scenarios like slow AI processing tasks.

## Features

- **Asynchronous Processing**: Accepts requests and processes them in the background.
- **Status Tracking**: Ability to query the status of a specific job using its unique ID.
- **FastAPI Framework**: Utilizes FastAPI for high performance, automatic documentation, and validation.

## Prerequisites

- Python 3.8+

## Installation

1. Clone the repository (if applicable).
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the development server using `uvicorn`:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Endpoints

### 1. Root & Info
- **Endpoint:** `GET /`
- **Description:** Returns basic information about the API and available endpoints.

### 2. Health Check
- **Endpoint:** `GET /health`
- **Description:** Checks if the API is up and running.

### 3. Create Analysis Job
- **Endpoint:** `POST /analyze`
- **Description:** Submits a new text analysis job to the background queue.
- **Request Body:**
  ```json
  {
    "text": "The text you want to process"
  }
  ```
- **Response:** Returns `HTTP 202 Accepted` along with the `job_id` and a `status_url` to track the progress.

### 4. Check Job Status
- **Endpoint:** `GET /jobs/{job_id}`
- **Description:** Retrieves the current status and results of a specific job using its `job_id`.
- **Response:**
  ```json
  {
    "job_id": "uuid-string",
    "status": "pending | processing | completed | failed",
    "result": { ... },
    "error": null
  }
  ```

## Documentation

Once the application is running, you can access the automatic interactive API documentation provided by FastAPI:
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc