# Part 3: Hooking FastAPI Endpoints up to a Postgres Database

**Goal:** Connect FastAPI routes to the PostgreSQL database via a repository pattern.

## Key Topics
- Implement CleaningsRepository as a database interface.
- Write SQL queries (using databases package) for creating cleaning records.
- Expose a POST endpoint to create cleaning jobs.
- Use FastAPI interactive docs to test the first real database write.

## Outcome
First working CRUD-like endpoint that persists data to Postgres.

Source series: Jeff Astor - Up and Running with FastAPI
