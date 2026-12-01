# Product Price Comparison & Sorting System (CLI)

A modular, terminal-based Python application powered by **SQLite3** and **CSV** that helps users compare product prices across multiple stores, sort products using classic sorting algorithms, filter by price range or category, and export price comparison reports to CSV — **without any GUI or web interface**.

> **Note:** All pre-loaded prices in `data/sample_products.csv` and `product_comparison.db` are **demo/sample prices** for educational and demonstration purposes. They are not live prices fetched from external shopping websites.

---

## Table of Contents
1. [Project Overview](#1-project-overview)
2. [Technology Stack](#2-technology-stack)
3. [Project Folder Structure](#3-project-folder-structure)
4. [Database Design](#4-database-design)
5. [Features](#5-features)
6. [Installation Instructions](#6-installation-instructions)
7. [Step-by-Step Execution Instructions](#7-step-by-step-execution-instructions)
8. [Sample Terminal Output](#8-sample-terminal-output)

---

## 1. Project Overview

The **Product Price Comparison & Sorting System** enables users to:
- Compare prices of the same product across multiple stores (`Amazon`, `Flipkart`, `Croma`, `Reliance Digital`, `Local Store`) and calculate potential savings.
- Sort product listings by price (Low to High or High to Low) using **Bubble Sort**, **Selection Sort**, **Insertion Sort**, or Python's built-in `sorted()`.
- Search by product name, browse by category, filter by minimum/maximum price range, and export full comparison reports to CSV.
- Manage products, stores, and multi-store pricing through an **Admin Panel**.

---

## 2. Technology Stack

- **Language:** Python 3 (Standard Library only)
- **Database:** SQLite3 (`product_comparison.db`)
- **Data Handling:** CSV (`csv` module)
- **Interface:** Command Line Interface (CLI) — no GUI, no Tkinter, no web framework
- **Sorting Algorithms:** Bubble Sort, Selection Sort, Insertion Sort, and Python Built-in `sorted()`

---

## 3. Project Folder Structure

```text
Product_Price_Comparison/
│
├── main.py                  # Main CLI menu, Admin Login & application controller
├── database.py              # SQLite3 connection, schema setup, CSV seeding, input helpers
├── products.py              # Product CRUD, product details, and store price management
├── stores.py                # Store CRUD operations
├── comparison.py            # Store price comparison, cheapest & most expensive product
├── sorting.py               # Bubble Sort, Selection Sort, Insertion Sort, built-in sorted()
├── search.py                # Search by name, view by category, filter by price range
├── reports.py               # Terminal comparison report & CSV export
├── product_comparison.db    # SQLite3 database (auto-created & seeded on first run)
├── requirements.txt         # Dependency specification (Python Standard Library only)
├── README.md                # Project documentation
│
└── data/
    └── sample_products.csv  # 22 demo/sample products across 6 categories & 5 stores
```

---

## 4. Database Design

The SQLite database `product_comparison.db` contains three normalized tables with foreign key constraints enabled:

| Table | Columns |
|---|---|
| **Products** | `product_id` (PK), `product_name` (UNIQUE), `category`, `brand`, `description` |
| **Stores** | `store_id` (PK), `store_name` (UNIQUE), `location` |
| **Prices** | `price_id` (PK), `product_id` (FK), `store_id` (FK), `price` (> 0), `availability`, `last_updated` |

---

## 5. Features

### User Features
- **View All Products** with store count and lowest available price
- **Search Products by Name** with optional full product details view
- **Compare Product Prices** across stores, highlighting the cheapest store and potential savings
- **Sort Products by Price** (Low to High & High to Low) using Bubble Sort, Selection Sort, Insertion Sort, or `sorted()`
- **Find Cheapest & Most Expensive Products**
- **Filter Products by Price Range** (Min & Max INR)
- **View Products by Category** (`Electronics`, `Mobile Phones`, `Laptops`, `Clothing`, `Home Appliances`, `Accessories`)
- **Generate Price Comparison Report** and **Export Report to CSV**

### Admin Features (Option `1. Admin Login`)
- Default Demo Credentials: **Username:** `admin` | **Password:** `admin123`
- Add, Update, and Delete Products
- Add / Update Multiple Store Prices for any product
- Manage Store Information (Add, Update, Delete, View Stores)

---

## 6. Installation Instructions

1. **Ensure Python 3.8+** is installed on your machine:
   ```bash
   python --version
   ```
2. **Clone or download** the repository:
   ```bash
   git clone <your-repo-url>
   cd Product_Price_Comparison
   ```
3. **Install dependencies** (none required beyond Python's Standard Library):
   ```bash
   pip install -r requirements.txt
   ```

---

## 7. Step-by-Step Execution Instructions

1. Open your terminal or command prompt inside the `Product_Price_Comparison/` directory.
2. Run the application:
   ```bash
   python main.py
   ```
3. On first execution, `database.py` automatically creates `product_comparison.db` and imports all 22 sample products from `data/sample_products.csv`.
4. Choose any option (`1`–`14`) from the menu:
   - Enter `1` and log in with `admin` / `admin123` to access Admin features.
   - Enter `5` and type `Samsung Galaxy S24` to compare prices across stores.
   - Enter `6` or `7` and choose `1`–`4` to test Bubble Sort, Selection Sort, Insertion Sort, or `sorted()`.
   - Enter `13` to export the full comparison report to `data/price_comparison_report.csv`.
   - Enter `14` to exit cleanly.

---

## 8. Sample Terminal Output

```text
[INFO] Note: All pre-loaded prices are demo/sample prices for demonstration.

========== PRODUCT PRICE COMPARISON SYSTEM ==========

1. Admin Login
2. Add Product
3. View All Products
4. Search Product
5. Compare Product Prices
6. Sort Products by Price (Low to High)
7. Sort Products by Price (High to Low)
8. Find Cheapest Product
9. Find Most Expensive Product
10. Filter Products by Price Range
11. View Products by Category
12. Generate Price Comparison Report
13. Export Report to CSV
14. Exit

Enter Your Choice: 5

--- Compare Product Prices ---
Enter Product Name to compare: Samsung Galaxy S24

Product: Samsung Galaxy S24 (Demo/Sample Prices)

Store Name          Price
--------------------------------
Amazon              ₹59,999
Flipkart            ₹57,999
Local Store         ₹60,500

Cheapest Store: Flipkart
Lowest Price: ₹57,999
Highest Price: ₹60,500
Potential Savings: ₹2,501
```
