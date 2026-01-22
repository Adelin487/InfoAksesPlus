from app.utils.supabase_client import supabase

class RulesModel:
    def get_all(self):
        response = supabase.table("simplification_rules").select(
            "pattern, replacement"
        ).execute()

        return response.data or []
