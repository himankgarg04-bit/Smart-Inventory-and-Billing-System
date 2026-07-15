<div align="center">

# 🏪 Smart Inventory & Billing System

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=FF6B6B&center=true&vCenter=true&width=600&lines=Inventory+Management+Made+Smart;Real-time+Sales+%26+Billing;Analytics+%26+Insights+at+a+Glance" alt="Typing SVG" />

<br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgresql.org)
[![psycopg2](https://img.shields.io/badge/psycopg2-Database_Driver-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://pypi.org/project/psycopg2/)

<br/>

> A **full-stack, web-based** Inventory and Billing Management System built with **Python + Streamlit + PostgreSQL** — offering real-time CRUD operations, dynamic analytics, automatic bill generation, and an intuitive multi-page navigation experience.

</div>

---

## 📸 Application Preview

> *Navigate across all modules seamlessly through the sidebar*

| 🏠 Dashboard | 👥 Customer Management |
|:---:|:---:|
| ![Dashboard](SS/Screenshot%202026-07-14%20235822.png) | ![Customer Management](SS/Screenshot%202026-07-14%20235841.png) |

| 📦 Product Management | 💰 Sales Management |
|:---:|:---:|
| ![Product Management](SS/Screenshot%202026-07-14%20235900.png) | ![Sales Management](SS/Screenshot%202026-07-14%20235943.png) |

---

## 📋 Table of Contents

- [✨ Features](#-features)
- [🗂️ Project Structure](#️-project-structure)
- [🛠️ Tech Stack](#️-tech-stack)
- [🚀 Getting Started](#-getting-started)
- [📱 Pages & Modules](#-pages--modules)
  - [🏠 Dashboard](#-dashboard)
  - [👥 Customer Management](#-customer-management)
  - [📦 Product Management](#-product-management)
  - [💰 Sales Management](#-sales-management)
  - [📈 Analytics & Reports](#-analytics--reports)
- [🗄️ Database Schema](#️-database-schema)
- [🔌 Database Connection](#-database-connection)
- [👨‍💻 Author](#-author)

---

## ✨ Features

<table>
<tr>
<td>

### 📊 Dashboard
- Live KPI metrics (Customers, Products, Sales)
- At-a-glance system health status
- Instant database connection indicator

</td>
<td>

### 👥 Customers
- Add, View, Update, Delete customers
- Full contact management
- Auto-synced ID sequences

</td>
</tr>
<tr>
<td>

### 📦 Products
- Complete CRUD for inventory items
- Track name, description, price & quantity
- Auto stock deduction on sale

</td>
<td>

### 💰 Sales & Billing
- Create sales tied to customers
- Add multiple line items per sale
- Auto-calculated totals & bill generation

</td>
</tr>
<tr>
<td>

### 📈 Analytics
- Sales Summary with trend charts
- Date-range filtered reports
- Top Selling Products bar chart
- Low Stock Alerts
- Customer Purchase History

</td>
<td>

### 🔄 Smart DB Layer
- Auto-reconnect on connection drop
- Proxy pattern for resilient DB access
- PostgreSQL sequence sync after mutations

</td>
</tr>
</table>

---

## 🗂️ Project Structure

```
📁 Smart Inventory and Billing System/
│
├── 📁 Data/
│   ├── 🐍 app.py           # Main Streamlit web application (all pages & UI)
│   ├── 🐍 main.py          # CLI entry point (legacy menu-based runner)
│   ├── 🐍 database.py      # DB connection manager (resilient proxy pattern)
│   ├── 🐍 customers.py     # Customer model & CRUD operations
│   ├── 🐍 products.py      # Product model & inventory logic
│   ├── 🐍 sales.py         # Sales model & billing logic
│   └── 🐍 salesitem.py     # Sale line-item model
│
├── 📁 SS/                  # Application screenshots
│   ├── 🖼️ Screenshot ... (Dashboard)
│   ├── 🖼️ Screenshot ... (Customer Management)
│   ├── 🖼️ Screenshot ... (Product Management)
│   └── 🖼️ Screenshot ... (Sales Management)
│
└── 📄 README.md
```

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Frontend / UI** | [Streamlit](https://streamlit.io) | Web app framework, multi-page navigation |
| **Backend Logic** | Python 3.10+ | OOP models, business logic, analytics |
| **Database** | PostgreSQL | Persistent storage for all data |
| **DB Driver** | psycopg2 | Python → PostgreSQL adapter |
| **Data Viz** | Streamlit native charts | Line charts, bar charts for analytics |

---

## 🚀 Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.10+
- PostgreSQL (running locally on port `5432`)
- pip

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/smart-inventory-billing-system.git
cd smart-inventory-billing-system
```

### 2️⃣ Install dependencies

```bash
pip install streamlit psycopg2
```

### 3️⃣ Configure the database

In `Data/database.py`, update your PostgreSQL credentials:

```python
con = psycopg2.connect(
    host="localhost",
    database="your_database_name",   # ← Update
    user="your_username",            # ← Update
    password="your_password",        # ← Update
    port="5432"
)
```

> **Note:** Make sure you have a PostgreSQL database created before running the app. Tables are auto-created on first launch.

### 4️⃣ Run the application

```bash
cd Data
streamlit run app.py
```

The app will open automatically at **http://localhost:8501** 🎉

---

## 📱 Pages & Modules

---

### 🏠 Dashboard

> **The control center of the entire system**

The Dashboard greets users with a clean summary view featuring **three live KPI metrics** queried directly from the PostgreSQL database:

| Metric | Description |
|---|---|
| 📋 Total Customers | Count of all registered customers |
| 📦 Total Products | Count of all products in inventory |
| 💰 Total Sales | Count of all completed sales transactions |

```
Navigation → Dashboard
```

![Dashboard Preview](SS/Screenshot%202026-07-14%20235822.png)

---

### 👥 Customer Management

> **Complete lifecycle management for your customers**

Offers four core actions via a radio button selector:

| Action | What it does |
|---|---|
| ➕ **Add Customer** | Form to register a new customer with name & contact |
| 📋 **View All Customers** | Lists all customers with their ID and contact details |
| ✏️ **Update Customer** | Dropdown selector → pre-filled form → update name/contact |
| 🗑️ **Delete Customer** | Dropdown selector → confirm → permanently remove |

```python
# Backed by customers.py
Customer.insert_customer(name, contact)
Customer.get_all_customers()
Customer.update_customer(id, name, contact)
Customer.delete_customer(id)
```

![Customer Management Preview](SS/Screenshot%202026-07-14%20235841.png)

---

### 📦 Product Management

> **Full inventory control with real-time stock tracking**

Offers four core actions for managing your product catalog:

| Action | What it does |
|---|---|
| 📋 **View All Products** | Lists all products: name, description, price, quantity |
| ➕ **Add New Product** | Form with name, description, price, and initial stock quantity |
| ✏️ **Update Product** | Select product → edit all fields → save changes |
| 🗑️ **Delete Product** | Select product → confirm → remove from inventory |

> 💡 Stock quantity is **automatically decremented** when items are added to a sale.

![Product Management Preview](SS/Screenshot%202026-07-14%20235900.png)

---

### 💰 Sales Management

> **End-to-end sale creation and professional bill generation**

Three powerful sub-modules:

#### 🆕 Create New Sale
1. Select a **customer** from the dropdown
2. Choose a **sale date**
3. **Add multiple products** as line items — each with custom quantity and price
4. Click **"Finish Sale"** to compute and save the final total

#### 📋 View All Sales
- Displays all sales sorted by **most recent date**
- Shows: Sale ID, Customer Name, Date, Total Amount

#### 🧾 Generate Bill
- Select any sale ID from the dropdown
- Click **Generate Bill** to produce a formatted invoice:
  - Customer info & sale date
  - Itemized product list (Qty × Price = Line Total)
  - Grand total amount

![Sales Management Preview](SS/Screenshot%202026-07-14%20235943.png)

---

### 📈 Analytics & Reports

> **Data-driven insights to power business decisions**

Five advanced analytics reports:

| Report | Description |
|---|---|
| 📊 **Sales Summary** | Total sales count + revenue + daily line chart trend |
| 📅 **Sales by Date Range** | Filter sales between two dates, tabular view + summary metrics |
| 🏆 **Top Selling Products** | Top 10 products by units sold — visualized as a bar chart |
| ⚠️ **Low Stock Alert** | Products with quantity < 10 flagged for restocking |
| 🧾 **Customer Purchase History** | Per-customer sales table + total spend metric |

---

## 🗄️ Database Schema

The system uses **4 relational tables** in PostgreSQL:

```sql
-- Customers Table
CREATE TABLE customers (
    id       SERIAL PRIMARY KEY,
    name     VARCHAR NOT NULL,
    contact  VARCHAR NOT NULL
);

-- Products / Inventory Table
CREATE TABLE products (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR NOT NULL,
    description TEXT,
    price       DECIMAL NOT NULL,
    quantity    INTEGER NOT NULL
);

-- Sales (Header) Table
CREATE TABLE sales (
    id            SERIAL PRIMARY KEY,
    customer_id   INTEGER REFERENCES customers(id),
    date          DATE NOT NULL,
    total_amount  DECIMAL DEFAULT 0.0
);

-- Sale Items (Line Items) Table
CREATE TABLE sale_items (
    id          SERIAL PRIMARY KEY,
    sale_id     INTEGER REFERENCES sales(id),
    product_id  INTEGER REFERENCES products(id),
    quantity    INTEGER NOT NULL,
    price       DECIMAL NOT NULL
);
```

---

## 🔌 Database Connection

The app uses a **resilient connection proxy** (`DBConnectionProxy`) that:

- ✅ Establishes a PostgreSQL connection on startup
- 🔄 **Auto-reconnects** if the connection drops mid-session
- 🛡️ Safely wraps `cursor()`, `commit()`, and `rollback()` operations
- 📡 Exposes connection `closed` status live on the UI

```python
# database.py — Smart connection proxy
class DBConnectionProxy:
    def _ensure_connection(self):
        if self._conn is None or self._conn.closed != 0:
            self._connect()   # Auto-reconnect!
```

---

## 👨‍💻 Author

<div align="center">

**Built with ❤️ using Python & Streamlit**

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/your-username)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/your-profile)

*If you found this project helpful, please consider giving it a ⭐ on GitHub!*

</div>

---

<div align="center">
<sub>Made with 🐍 Python | 🔴 Streamlit | 🐘 PostgreSQL</sub>
</div>
