# Part 10: User Owned Resources in FastAPI

**Goal:** Associate cleaning jobs with their owners and enforce ownership rules.

## Key Topics
- Add `owner` foreign key to cleanings table.
- Update create/list/get/update/delete logic to respect ownership.
- Only the owner can modify or delete their cleaning jobs.
- Populate owner information when returning cleaning resources.

## Outcome
Cleanings are properly owned by users; authorization is ownership-based.

Source series: Jeff Astor - Up and Running with FastAPI
