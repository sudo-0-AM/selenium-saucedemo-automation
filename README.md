# 🛒 Selenium E-Commerce Automation (SauceDemo)

This project automates an **end-to-end e-commerce workflow** on [saucedemo.com](https://www.saucedemo.com/) using **Python + Selenium**.  
It simulates a real customer journey — logging in, sorting products, adding them to the cart, and completing checkout — while capturing **screenshots** and saving **execution logs**.

---

## 🚀 Features
- 🔑 **Login Automation** with random test users  
- 🛍️ **Add all products** to cart  
- 🔄 **Product sorting** (randomized selection)  
- 📝 **Execution log** with timestamps  
- 📸 **Screenshots at key stages** (login, sort, checkout, etc.)  
- 🕶️ **Headless mode** for fast, UI-less execution  
- ✅ Assertions to verify correct navigation at each step  

---

## 🛠️ Tech Stack
- **Python 3.x**  
- **Selenium WebDriver** (GeckoDriver for Firefox)  

---

## 📂 Project Structure
```
selenium-saucedemo-automation/
│── main.py # Main automation script (execution flow)
│── config.py # Configurations (locators, credentials, URLs)
│── requirements.txt # Dependencies
│── screenshots-* # Auto-created folders with screenshots
│── execution_log-*.txt # Log file created per execution
```
---

## ▶️ Setup & Run

1. **Clone the repository**
    ```bash
   git clone https://github.com/your-username/saucedemo-automation.git
   cd saucedemo-automation
2. **Install Dependencies**
    ```bash
    pip install -r requirements.txt
3. **Run the script**
    ```bash
   python main.py

    