from app.config import SUPABASE_URL, SUPABASE_KEY
def supabase_headers():
    return {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json"
    }
def table_url(table_name: str) -> str:
    return f"{SUPABASE_URL}/rest/v1{table_name}"
