from supabase import create_client

# SUPABASE_URL = "https://zhxgqyslwqqamaoxiowr.supabase.co"
SUPABASE_URL = "https://zhxgqyslwqqamaoxiowr.storage.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InpoeGdxeXNsd3FxYW1hb3hpb3dyIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc4Mzc1MjAxNCwiZXhwIjoyMDk5MzI4MDE0fQ.Et4DOft8VdxKU9xASobrLMAznFGwAlguGDSPhwH0Tn8"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)