from fastapi import APIRouter, Request

router = APIRouter(tags=["stats"])


@router.post("/stats/visit")
async def record_visit(request: Request):
    # TODO: insert a row into the `visitors` table via supabase_client.
    raise NotImplementedError


@router.get("/stats/visitors")
def visitor_count():
    # TODO: return total visitor count from Supabase.
    raise NotImplementedError
