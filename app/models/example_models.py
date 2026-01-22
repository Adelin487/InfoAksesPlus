from app.config.supabase_config import supabase

class ExamplesModel:
    def get_all(self):
        response = supabase.table("text_examples").select("*").execute()
        return response.data
