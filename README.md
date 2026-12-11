# EDA Management System (Streamlit + Supabase)

A small Streamlit workspace for uploading CSV/Excel datasets, storing them in Supabase, editing rows, and exploring data with charts.

## 1. Create database tables

In Supabase, open **SQL Editor → New query**. Paste the contents of `supabase_schema.sql` and click **Run**.

## 2. Deploy on Streamlit Community Cloud

Push the files in this folder to the root of a GitHub repository. Do not commit `.streamlit/secrets.toml` or any real secret key.

Create a Streamlit app from that repository with `app.py` as the main file.

## 3. Add Streamlit secrets

In Streamlit Community Cloud, open your app's **Settings → Secrets** and add:

```toml
SUPABASE_URL = "https://YOUR_PROJECT_ID.supabase.co"
SUPABASE_SERVICE_KEY = "YOUR_SUPABASE_SECRET_KEY"
APP_PASSWORD = "YOUR_PRIVATE_APP_PASSWORD"
```

Use the Supabase **Secret API key** (server-side only), not the publishable key. Never put it in GitHub or share it publicly.

## 4. Run locally (optional)

```bash
pip install -r requirements.txt
streamlit run app.py
```

Create `.streamlit/secrets.toml` locally using the same TOML values shown above.

## Notes

- Data is stored in Supabase and persists across app restarts.
- The app password is a shared workspace password, not separate user accounts.
- The service key has privileged access; keep it only in Streamlit secrets.
