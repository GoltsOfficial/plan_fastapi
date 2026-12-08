# Part 25: Populating Cleaning Jobs with User Offers in FastAPI

**Goal:** Populate cleaning resources returned by the API with their associated offers (and total_offers count). Resolve circular import issues between CleaningPublic and OfferPublic models.

## Key Topics & Changes

### 1. Updating the CleaningPublic Model
- Add `offers: List[OfferPublic]` and `total_offers: int` fields to `CleaningPublic`.
- Circular import problem appears because `OfferPublic` already references `CleaningPublic`.
- Solutions explored:
  - Postponed annotations (`from __future__ import annotations` + `List["OfferPublic"]` + `update_forward_refs`).
  - Moving public models to a separate file.
  - Removing the nested cleaning from OfferPublic.
- Chosen approach: postponed annotations.

### 2. Fixing broken tests after model change
- Exclude new fields (`offers`, `total_offers`) in `update_cleaning` repository method.
- Adjust `test_get_cleaning_by_id` and other tests that compare model dumps.

### 3. Populating Cleaning Jobs with their Offers
- New fixture `test_cleaning_with_offers` in `conftest.py`.
- New tests:
  - Owner requesting their own cleanings receives full offers list.
  - Non-owner / non-offer-user receives only `total_offers` count (no offer details).
- Inject `OffersRepository` into `CleaningsRepository`.
- Extend `populate_cleaning` method with `populate_offers` flag:
  - Always set `total_offers`.
  - When `populate_offers=True` (owner case) attach full list of offers.
  - Otherwise attach only the offer belonging to the requesting user (if any).

### 4. Populating Offers themselves
- Update `OffersRepository` methods to return `OfferPublic` instead of `OfferInDB`.
- Add `populate_offer` that attaches the full user profile.
- Pass `requesting_user` where needed (especially in `create_offer_for_cleaning`).
- Fix routes and fixtures accordingly.

### 5. Final repository polish
- `create_cleaning` returns `CleaningPublic` with `total_offers=0`.
- `update_cleaning` also populates offers for the owner.
- Remaining test fixes for owner comparison and model parsing.

## Outcome
Cleaning resources are now enriched with offer data according to the requester’s relationship to the job. The circular dependency is solved, and the test suite is green again. Next step is updating the React frontend to take advantage of the new structure.

## Resources mentioned in the original post
- Pydantic circular import discussions on GitHub.

Source: https://jeffastor.com/blog/populating-cleaning-jobs-with-offers-in-fastapi/
