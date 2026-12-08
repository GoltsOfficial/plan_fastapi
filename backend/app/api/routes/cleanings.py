from fastapi import APIRouter


router = APIRouter()


@router.get("/", name="cleanings:get-all-cleanings")
async def get_all_cleanings() -> list:
    """
    Dummy endpoint - returns a hard-coded list of cleaning jobs.
    Will be replaced with real database logic in later parts.
    """
    return [
        {"id": 1, "name": "My first cleaning", "cleaning_type": "spot_clean", "price": 29.99},
        {"id": 2, "name": "Kitchen deep clean", "cleaning_type": "full_clean", "price": 89.99},
    ]
