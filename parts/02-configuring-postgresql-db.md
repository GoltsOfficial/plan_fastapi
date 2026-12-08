# Part 2: Configuring a PostgreSQL DB with your Dockerized FastAPI App

**Goal:** Add a PostgreSQL database to the Dockerized FastAPI setup and prepare for migrations.

## Key Topics
- Add PostgreSQL service to docker-compose.
- Configure environment variables and database connection settings.
- Introduce SQLAlchemy / databases package and Alembic for migrations.
- Create initial models and migration scripts for the cleaning resources table.
- Columns: id, name, description, cleaning_type, price.

## Outcome
Working database layer ready to be connected to FastAPI endpoints.

Source series: Jeff Astor - Up and Running with FastAPI
