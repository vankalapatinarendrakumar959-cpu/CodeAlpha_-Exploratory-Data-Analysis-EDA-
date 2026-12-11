# Customer Sales EDA Dashboard

An interactive deployment of the Customer Sales Exploratory Data Analysis project using Python, Pandas, Plotly, and Streamlit.

## Project contents

- `app.py` — Streamlit dashboard.
- `customer_sales_dataset.csv.xlsx` — project dataset.
- `requirements.txt` — Python dependencies.
- `EDA_Internship_Task.ipynb` — original EDA notebook (optional; add it to the repository if you want to preserve the analysis workflow).

## Run locally

1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL printed in the terminal (usually `http://localhost:8501`).

## Deploy on Streamlit Community Cloud

1. Push `app.py`, `requirements.txt`, and `customer_sales_dataset.csv.xlsx` to the root of your GitHub repository.
2. Keep the repository public, or grant Streamlit access to a private repository.
3. Sign in at https://share.streamlit.io/ using GitHub.
4. Select **Create app**.
5. Choose your repository, branch (`main`), and main file path (`app.py`).
6. Select **Deploy** and wait for the build to finish.
7. Open the generated public app URL and test the filters, charts, and data table.

## Dataset

The dashboard expects these columns:

`Customer_ID`, `Age`, `Gender`, `City`, `Product`, `Quantity`, `Price`, `Discount`, `Sales`, `Rating`.

You can also upload a CSV or Excel file with the same columns using the dashboard sidebar.

## EDA highlights from the supplied dataset

- 30 records and 10 columns.
- No missing values or duplicate rows.
- Laptop has the highest total sales.
- Vijayawada has the highest city-level revenue.
- Average customer age is approximately 33.73 years.

The dashboard recalculates its metrics from the dataset and selected filters.
