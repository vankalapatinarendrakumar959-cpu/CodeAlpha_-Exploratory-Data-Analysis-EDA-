# 📊 EDA Management System

## 🌐 Live Website

🚀 [**Open EDA Management System Live Dashboard**](https://6zszsgyw4iwesijh3q7xpm.streamlit.app/)

## 📌 Overview

The EDA Management System is a Python-based web application built using Streamlit. It helps users upload, manage, explore, analyze, and visualize datasets through an interactive dashboard.

The application uses Supabase for permanent database storage and provides an interactive interface for dataset management and exploratory data analysis.

## ✨ Features

- Upload CSV and Excel datasets
- Store datasets permanently using Supabase
- Add, edit, and delete dataset records
- Interactive data tables
- Filter and explore datasets
- Generate charts and visualizations
- View dataset information and statistics
- Download filtered datasets in CSV and Excel formats
- Password-protected application access
- Interactive Streamlit dashboard

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application and dashboard |
| Pandas | Data manipulation and analysis |
| Plotly | Interactive charts and visualizations |
| Supabase | Database storage |
| OpenPyXL | Excel file handling |

## 📂 Project Structure

```text
EDA-Management-System/
│
├── app.py
├── requirements.txt
├── supabase_schema.sql
├── secrets.example.toml
├── customer_sales_dataset.csv.xlsx
├── EDA_Internship_Task.ipynb
├── README.md
└── .gitignore
```

## 📊 Dataset Information

### Customer Sales Dataset

The project uses a Customer Sales Dataset for exploring and analyzing customer and sales information.

Dataset features include:

- Age
- City
- Price
- Sales
- Gender
- Rating
- Product
- Discount
- Quantity
- Customer ID

The application allows users to explore the dataset, view records, edit data, and generate visualizations.

## 📸 Project Demo

### EDA Dashboard Screenshots (PDF)
[📄 View EDA Dashboard Demo PDF](https://github.com/vankalapatinarendrakumar959-cpu/CodeAlpha_-Exploratory-Data-Analysis-EDA-/blob/main/EDA_Dashboard_Demo.pdf.pdf?utm_source=chatgpt.com)

The demo PDF includes screenshots of the application interface, dataset management, dashboard analysis, charts, and descriptive statistics.

## 💻 Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/vankalapatinarendrakumar959-cpu/CodeAlpha_-Exploratory-Data-Analysis-EDA-.git
```

### 2. Open the Project Folder

```bash
cd CodeAlpha_-Exploratory-Data-Analysis-EDA-
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Supabase Credentials

Configure the following secrets in Streamlit:

- SUPABASE_URL
- SUPABASE_SERVICE_KEY
- APP_PASSWORD

### 5. Configure the Database

Run the SQL commands in `supabase_schema.sql` using the Supabase SQL Editor.

### 6. Run the Application

```bash
streamlit run app.py
```

## ☁️ Deployment

The application is deployed using Streamlit Community Cloud.

The GitHub repository is connected to Streamlit Cloud for application deployment and updates.

### Deployment Technologies

- GitHub
- Streamlit Community Cloud
- Supabase

## 🔐 Security

- Application access is password protected.
- Supabase credentials are configured using Streamlit Secrets.
- Actual database secret keys and application passwords must never be committed to GitHub.

## 🎯 Project Objectives

- Simplify dataset management
- Perform exploratory data analysis
- Enable interactive data exploration
- Generate meaningful visualizations
- Store dataset information using cloud database services
- Provide a user-friendly web dashboard

## 👨‍💻 Author

**Veeraraghavulu**

## 📜 License

This project is intended for educational and internship purposes.
