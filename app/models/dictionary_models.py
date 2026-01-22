from app.config.supabase_config import supabase

class DictionaryModel:
    def get_all(self):
        response = supabase.table("formal_words").select("*").execute()
        return response.data
