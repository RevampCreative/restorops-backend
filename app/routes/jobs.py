from fastapi import APIRouter, HTTPException
import requests
from app.database import supabase_headers, table_url
router = APIRouter()
@router.get("/jobs")
def get_jobs():
    response = requests.get(
        table_url("jobs"),
        headers=supabase_headers(),
        params={"select": "*"}
    )
    if response.status_code !=200:
        raise HTTPException(status_code=response.status_code, detail=response.text)
    return response.json()
