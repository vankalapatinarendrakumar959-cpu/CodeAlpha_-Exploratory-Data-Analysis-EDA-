# EDA Management System

## Overview
The EDA Management System is a Python-based web application built using Streamlit. It helps users upload, manage, explore, analyze, and visualize datasets through an interactive dashboard.

## Features
- Upload CSV and Excel datasets.
- Store datasets permanently using Supabase.
- Add, edit, and delete dataset records.
- Interactive data tables.
- Filter and explore datasets.
- Generate charts and visualizations.
- Download filtered datasets in CSV and Excel formats.
- Password-protected application access.

## Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- Supabase
- OpenPyXL

## Project Structure
- `app.py` – Main Streamlit application.
- `requirements.txt` – Required Python packages.
- `supabase_schema.sql` – Database table setup.
- `customer_sales_dataset.csv.xlsx` – Sample dataset.
- `EDA_Internship_Task.ipynb` – Original EDA notebook.
- `.gitignore` – Excludes sensitive files.

## Local Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/vankalapatinarendrakumar959-cpu/CodeAlpha_-Exploratory-Data-Analysis-EDA-.git
   ```

2. Open the project folder:

   ```bash
   cd CodeAlpha_-Exploratory-Data-Analysis-EDA-
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure Supabase credentials using Streamlit secrets.

5. Run the application:

   ```bash
   streamlit run app.py
   ```

## Supabase Configuration

The application uses Supabase for permanent database storage.

Run the SQL commands in `supabase_schema.sql` using the Supabase SQL Editor.

Configure these secrets in Streamlit Community Cloud:

- `SUPABASE_URL`
- `SUPABASE_SERVICE_KEY`
- `APP_PASSWORD`

Never publish your actual secret key or password in GitHub.

## Deployment

The application can be deployed using Streamlit Community Cloud by connecting this GitHub repository and configuring the required secrets.

## Author
Veeraraghavulu

## License
This project is intended for educational and internship purposes.
