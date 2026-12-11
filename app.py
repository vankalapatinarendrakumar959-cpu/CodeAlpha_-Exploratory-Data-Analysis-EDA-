from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Customer Sales EDA Dashboard",
    page_icon="📊",
    layout="wide",
)

DATA_FILE = Path(__file__).parent / "customer_sales_dataset.csv.xlsx"

REQUIRED_COLUMNS = {
    "Customer_ID", "Age", "Gender", "City", "Product",
    "Quantity", "Price", "Discount", "Sales", "Rating"
}

@st.cache_data
def load_data(source):
    if str(source).lower().endswith((".xlsx", ".xls")):
        data = pd.read_excel(source)
    else:
        data = pd.read_csv(source)
    data.columns = data.columns.astype(str).str.strip()
    missing = REQUIRED_COLUMNS - set(data.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))
    return data

st.title("📊 Customer Sales Exploratory Data Analysis")
st.caption("Interactive dashboard built with Python, Pandas, and Plotly.")

with st.sidebar:
    st.header("Data")
    uploaded_file = st.file_uploader(
        "Upload a customer sales file",
        type=["xlsx", "xls", "csv"],
        help="Upload an Excel or CSV file with the same columns as the project dataset.",
    )

try:
    if uploaded_file is not None:
        df = load_data(uploaded_file)
    elif DATA_FILE.exists():
        df = load_data(DATA_FILE)
    else:
        st.error("Dataset not found. Add customer_sales_dataset.csv.xlsx to the repository or upload it in the sidebar.")
        st.stop()
except Exception as exc:
    st.error(f"Could not read the dataset: {exc}")
    st.stop()

with st.sidebar:
    st.divider()
    st.subheader("Dashboard filters")
    cities = sorted(df["City"].dropna().unique().tolist())
    products = sorted(df["Product"].dropna().unique().tolist())
    selected_cities = st.multiselect("City", cities, default=cities)
    selected_products = st.multiselect("Product", products, default=products)

filtered = df[
    df["City"].isin(selected_cities) &
    df["Product"].isin(selected_products)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

total_sales = filtered["Sales"].sum()
avg_sales = filtered["Sales"].mean()
avg_age = filtered["Age"].mean()
avg_rating = filtered["Rating"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total sales", f"₹{total_sales:,.0f}")
c2.metric("Average sale", f"₹{avg_sales:,.0f}")
c3.metric("Average customer age", f"{avg_age:.1f}")
c4.metric("Average rating", f"{avg_rating:.2f} / 5")

st.divider()

left, right = st.columns(2)
with left:
    product_sales = (
        filtered.groupby("Product", as_index=False)["Sales"]
        .sum().sort_values("Sales", ascending=False)
    )
    fig = px.bar(
        product_sales, x="Product", y="Sales",
        title="Total sales by product", text_auto=".2s",
        color="Product"
    )
    fig.update_layout(showlegend=False, yaxis_title="Sales (₹)")
    st.plotly_chart(fig, use_container_width=True)

with right:
    city_sales = (
        filtered.groupby("City", as_index=False)["Sales"]
        .sum().sort_values("Sales", ascending=False)
    )
    fig = px.bar(
        city_sales, x="City", y="Sales",
        title="Revenue by city", text_auto=".2s",
        color="City"
    )
    fig.update_layout(showlegend=False, yaxis_title="Revenue (₹)")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    fig = px.scatter(
        filtered, x="Discount", y="Sales", color="Product",
        hover_data=["City", "Quantity", "Rating"],
        title="Discount versus sales"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.scatter(
        filtered, x="Rating", y="Sales", color="Product",
        hover_data=["City", "Discount", "Quantity"],
        title="Customer rating versus sales"
    )
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    fig = px.box(filtered, y="Sales", points="all", title="Sales outlier check")
    st.plotly_chart(fig, use_container_width=True)

with right:
    numeric = filtered.select_dtypes(include="number")
    corr = numeric.corr()
    fig = px.imshow(
        corr, text_auto=".2f", aspect="auto",
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1, title="Correlation heatmap"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Data quality checks")
q1, q2, q3 = st.columns(3)
q1.metric("Rows", f"{len(filtered):,}")
q2.metric("Missing values", f"{int(filtered.isna().sum().sum()):,}")
q3.metric("Duplicate rows", f"{int(filtered.duplicated().sum()):,}")

with st.expander("View filtered dataset"):
    st.dataframe(filtered, use_container_width=True)

st.caption("Note: Correlation shows association, not proof of causation.")
