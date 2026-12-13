# FastAPI Starter Project

A foundational FastAPI web service featuring a root route, a `/health` check endpoint, and automated unit testing.

## Running the Project

To start the development server, in terminal use the below command:
```bash
uv run fastapi dev app/main.py
```
## Running the test
To run the tests, in terminal use the below command:

```bash
uv run pytest
```
Server starts at http://127.0.0.1:8000
Documentation at http://127.0.0.1:8000/docs

## Docker Command to build and Run

To build using docker, in terminal use the below command:

```bash
docker build -t fde-api .
```

To run using docker, in terminal use the below command:

```bash
docker run --rm -p 8000:8000 fde-api
```

Note: If built and run by docker, the tests run automatically in github action whenever there is a commit and push.





