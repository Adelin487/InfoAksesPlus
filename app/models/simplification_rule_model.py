from app.config.supabase_config import supabase

class SimplificationRuleModel:
    def get_all(self):
        response = supabase.table("simplification_rules").select("*").execute()
        return response.data
