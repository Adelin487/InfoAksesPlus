from app.config.supabase_config import supabase

data = supabase.table("simplification_rules").select("*").execute().data
print(data)
