# 👕 AtliQ T-Shirts Database Q&A  

## 📌 Project Overview  
This is an **interactive Streamlit application** that enables users to query a **retail database** using **natural language questions**.  
It leverages **LangChain**, **Google Gemini LLM**, and a **MySQL database** to dynamically generate SQL queries, fetch results, and present them in a clean interface.  

A **custom discount-aware SQL agent** ensures that all revenue and pricing queries are calculated with the correct discount logic.  

---

## 🔧 Tech Stack  

- **Python 3.10+**  
- **LangChain** (SQL Agent)  
- **Google Gemini API** (Generative AI)  
- **Streamlit** (UI)  
- **MySQL + SQLAlchemy** (database backend)  
- **dotenv** (environment management)  

---

## 🚀 Features & Implementation  

### 1. 💬 Natural Language Querying  
- Users can ask questions like:  
  - *“How many T-shirts do we have left for Nike in extra small size and white color?”*  
  - *“If we sell all Levi’s T-shirts today with discounts applied, how much revenue will we generate?”*  

### 2. 🧠 LangChain SQL Agent with Gemini  
- Dynamically generates SQL queries from natural language.  
- Handles complex joins and aggregations automatically.  

### 3. 🏷️ Discount-Aware Agent  
- Custom prefix ensures discount-related queries follow these rules:  
  1. `price * stock_quantity` per product.  
  2. Group by `t_shirt_id` for multiple discount entries.  
  3. Use `LEFT JOIN` with discounts table.  
  4. Handle missing discounts with `COALESCE(pct_discount, 0)`.  
  5. Apply formula → `total_amount * ((100 - discount)/100)`.  
  6. Sum discounted amounts for final revenue.  

### 4. 🎨 Streamlit Interface  
- Simple Q&A layout with:  
  - **Text input box** for questions.  
  - **Answer section** with real-time database results.  

---

## 📱 Workflow  

1. **User Input** → Natural language question in Streamlit.  
2. **LangChain Agent** → Generates optimized SQL query.  
3. **Database Execution** → Fetches results from MySQL.  
4. **Output** → Streamlit displays the results clearly.  

---

## ✅ Best Practices Followed  

- API key stored in `.env` file for security.  
- DB credentials stored in a separate `database_credentials.py`.  
- Custom SQL prefix to **enforce discount calculation correctness**.  
- Modular code separation (`langchain_helper.py` for agent logic).  

---

## ⚙️ Local Development Setup  

### 1. Clone Repository  
```bash
git clone https://github.com/your-username/retail_insights_generator
cd atliq-tshirts-database-qa
```

### 2. Create virtual Environment  
```bash
python -m venv venv
# Activate venv:
# Mac/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables  
Create a .env file in the root directory:
```bash
GOOGLE_API_KEY=your_google_api_key_here
```
Also, update database_credentials.py with your MySQL credentials:
```bash
db_user = "your_username"
db_password = "your_password"
db_host = "localhost"
db_name = "atliq_tshirts"
```

### 5. Run the app  
```bash
streamlit run main.py
```

---

## 💡 Example Queries  

- "Show me the total stock available for Adidas."  
- "How many black medium-sized T-shirts are in stock?"  
- "Calculate today’s revenue if all Puma T-shirts are sold with discounts applied."  

---

## 💻 Developer  

**Kushal Mittal**  
📧 Email: [kushalmittal2022@gmail.com](mailto:kushalmittal2022@gmail.com)  
💼 LinkedIn: [linkedin.com/in/kushalmittal04](https://www.linkedin.com/in/kushalmittal04)  
🧑‍💻 GitHub: [@kushalmittal04](https://github.com/kushalmittal04)  

---