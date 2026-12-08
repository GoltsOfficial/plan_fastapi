# Part 8: Auth Dependencies in FastAPI

**Goal:** Protect routes using dependency injection and JWT validation.

## Key Topics
- Create reusable auth dependencies (`get_current_user`, `get_current_active_user`).
- Protect existing endpoints so only authenticated users can access them.
- Handle invalid/expired tokens gracefully.
- Update tests for authenticated requests.

## Outcome
All sensitive routes require a valid JWT.

Source series: Jeff Astor - Up and Running with FastAPI
