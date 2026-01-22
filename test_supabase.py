from app.config.supabase_config import supabase

# coba ambil 5 data dari tabel formal_words
response = supabase.table("formal_words").select("*").limit(5).execute()

print("STATUS RESPONSE:")
print(response)

print("\nDATA YANG DITERIMA:")
print(response.data)
