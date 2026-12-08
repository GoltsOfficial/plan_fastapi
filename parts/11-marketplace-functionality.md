# Part 11: Marketplace Functionality in FastAPI

**Goal:** Allow users to make offers (bids) on cleaning jobs and owners to accept/reject them.

## Key Topics
- Create `user_offers_for_cleanings` table with status field.
- OffersRepository and related models.
- Endpoints for creating, listing, accepting and rejecting offers.
- Business rules: only owner can accept; only one accepted offer; others rejected.

## Outcome
Core marketplace mechanics (bidding on jobs) are in place.

Source series: Jeff Astor - Up and Running with FastAPI
