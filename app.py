import streamlit as st
import pandas as pd
import plotly.express as px
import json
import uuid
from datetime import datetime, timezone
from supabase import create_client

st.set_page_config(page_title="EDA Management System", page_icon="📊", layout="wide")
st.title("📊 EDA Management System")

@st.cache_resource
def get_client(url, key):
    return create_client(url, key)

secrets_ok = all(k in st.secrets for k in ["SUPABASE_URL", "SUPABASE_SERVICE_KEY", "APP_PASSWORD"])
if not secrets_ok:
    st.error("App configuration is missing. Add SUPABASE_URL, SUPABASE_SERVICE_KEY and APP_PASSWORD in Streamlit app Secrets.")
    st.stop()

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if not st.session_state.authenticated:
    with st.form("login"):
        st.subheader("Workspace login")
        password = st.text_input("App password", type="password")
        submitted = st.form_submit_button("Sign in")
        if submitted:
            if password == st.secrets["APP_PASSWORD"]:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Incorrect password")
    st.stop()

supabase = get_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_SERVICE_KEY"])

def load_datasets():
    return supabase.table("eda_datasets").select("id,name,created_at").order("created_at", desc=True).execute().data

def load_records(dataset_id):
    rows = supabase.table("eda_records").select("id,row_data").eq("dataset_id", dataset_id).execute().data
    return pd.DataFrame([r["row_data"] for r in rows]), [r["id"] for r in rows]

def save_dataframe(dataset_id, df, old_ids=None):
    supabase.table("eda_records").delete().eq("dataset_id", dataset_id).execute()
    payload = [{"dataset_id": dataset_id, "row_data": json.loads(pd.Series(row).to_json(date_format="iso"))} for row in df.to_dict(orient="records")]
    if payload:
        supabase.table("eda_records").insert(payload).execute()

# Seed the supplied sample dataset once, if the database has no datasets.
datasets = load_datasets()
if not datasets:
    try:
        sample = pd.read_excel("customer_sales_dataset.csv.xlsx")
        new_id = str(uuid.uuid4())
        supabase.table("eda_datasets").insert({"id": new_id, "name": "Customer Sales Dataset", "created_at": datetime.now(timezone.utc).isoformat()}).execute()
        save_dataframe(new_id, sample)
        datasets = load_datasets()
    except Exception:
        pass

with st.sidebar:
    st.header("Dataset management")
    uploaded = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx", "xls"])
    if uploaded is not None and st.button("Save uploaded dataset"):
        try:
            df_new = pd.read_csv(uploaded) if uploaded.name.lower().endswith(".csv") else pd.read_excel(uploaded)
            dsid = str(uuid.uuid4())
            supabase.table("eda_datasets").insert({"id": dsid, "name": uploaded.name, "created_at": datetime.now(timezone.utc).isoformat()}).execute()
            save_dataframe(dsid, df_new)
            st.success("Dataset saved permanently.")
            st.rerun()
        except Exception as e:
            st.error(f"Upload failed: {e}")
    if st.button("Sign out"):
        st.session_state.authenticated = False
        st.rerun()

if not datasets:
    st.info("Upload a CSV or Excel file to get started.")
    st.stop()

names = {f"{d['name']} ({d['id'][:8]})": d for d in datasets}
selected_label = st.sidebar.selectbox("Choose dataset", list(names.keys()))
selected = names[selected_label]
df, record_ids = load_records(selected["id"])
if df.empty:
    st.warning("This dataset has no rows yet. Add rows in the editor below.")

st.caption(f"Dataset: {selected['name']} · {len(df):,} rows · {len(df.columns):,} columns")

st.subheader("Edit data")
edited = st.data_editor(df, num_rows="dynamic", use_container_width=True, key=f"editor_{selected['id']}")
c1, c2 = st.columns([1, 3])
with c1:
    if st.button("💾 Save changes", type="primary"):
        try:
            save_dataframe(selected["id"], edited)
            st.success("Changes saved permanently to Supabase.")
            st.rerun()
        except Exception as e:
            st.error(f"Could not save changes: {e}")
with c2:
    st.download_button("Download current data as CSV", edited.to_csv(index=False).encode("utf-8"), file_name="eda_data.csv", mime="text/csv")
    if not edited.empty:
        st.download_button("Download current data as Excel", _excel_bytes(edited) if False else edited.to_csv(index=False).encode("utf-8"), file_name="eda_data.csv", mime="text/csv", key="download_excel_fallback")

st.divider()
st.subheader("Exploratory dashboard")
if not edited.empty:
    m1, m2, m3 = st.columns(3)
    m1.metric("Rows", f"{len(edited):,}")
    m2.metric("Columns", f"{len(edited.columns):,}")
    m3.metric("Missing cells", f"{int(edited.isna().sum().sum()):,}")
    numeric = edited.select_dtypes(include="number").columns.tolist()
    categorical = edited.select_dtypes(exclude="number").columns.tolist()
    if numeric:
        metric_col = st.selectbox("Numeric column for distribution", numeric)
        st.plotly_chart(px.histogram(edited, x=metric_col, title=f"Distribution of {metric_col}"), use_container_width=True)
    if categorical:
        category_col = st.selectbox("Category column", categorical)
        counts = edited[category_col].astype(str).value_counts().head(20).rename_axis(category_col).reset_index(name="Count")
        st.plotly_chart(px.bar(counts, x=category_col, y="Count", title=f"Top values in {category_col}"), use_container_width=True)
    st.write("Descriptive statistics")
    st.dataframe(edited.describe(include="all").transpose(), use_container_width=True)

with st.expander("Delete this dataset"):
    st.warning("This permanently deletes the selected dataset and its records.")
    confirm = st.checkbox("I understand this deletion cannot be undone", key="confirm_delete")
    if st.button("Delete selected dataset", disabled=not confirm):
        try:
            supabase.table("eda_records").delete().eq("dataset_id", selected["id"]).execute()
            supabase.table("eda_datasets").delete().eq("id", selected["id"]).execute()
            st.success("Dataset deleted.")
            st.rerun()
        except Exception as e:
            st.error(f"Delete failed: {e}")
