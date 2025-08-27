E-Commerce Website with Analytics Dashboard
📌 Overview

This project is a simple E-commerce website built with Flask (Python) that allows users to view products and simulate purchases.
It also includes an Analytics Dashboard to track sales performance, orders, and customer behavior.

The goal is to showcase full-stack development (web + backend) combined with data analytics/visualization skills.

⚡ Features

✅ Browse products with images and prices

✅ Simulate purchases (saved to CSV database)

✅ View Analytics Dashboard with:

Total Sales, Orders, and Customers (KPIs)

Sales by Year/Month

Top Products by Revenue

Interactive Charts using Chart.js

✅ Responsive design with Bootstrap + Custom CSS

🛠 Tech Stack

Backend: Flask (Python)

Frontend: HTML, CSS, Bootstrap

Database: CSV file (demo purpose, can be upgraded to MySQL/PostgreSQL)

Analytics: Chart.js (visualization)

Deployment: Works locally, can be deployed to Heroku / Render / Vercel

📂 Project Structure
ecommerce_project/
│── app.py              # Flask backend  
│── static/             # CSS, JS, images  
│   ├── style.css  
│   ├── chart.js  
│── templates/          # HTML pages  
│   ├── index.html      # Homepage (products)  
│   ├── dashboard.html  # Analytics Dashboard  
│── data/  
│   ├── orders.csv      # Order history  
│── README.md           # Documentation  

🚀 Getting Started
1️⃣ Clone Repository
git clone https://github.com/your-username/ecommerce-analytics.git
cd ecommerce-analytics

2️⃣ Install Dependencies
pip install flask pandas

3️⃣ Run the App
python app.py


App will run at: http://127.0.0.1:5000/


💡 Future Improvements

Add authentication (users & admin roles)

Store orders in MySQL instead of CSV

Add Power BI / Tableau integration for advanced analytics

Deploy live for public access

👨‍💻 Author

Aboubacar  Diarra
