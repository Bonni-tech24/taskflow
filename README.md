# TaskFlow

A small Python (FastAPI) task API backed by PostgreSQL, built across the
CEC437 DevOps lab sessions.

## Endpoints
- GET /healthz - liveness
- GET /readyz - readiness (checks the database)
- GET /tasks?done=true|false - list tasks
- POST /tasks - create a task
