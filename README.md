# 👟 Automated Shoe Store Chatbot

A Flask-based **Automated Shoe Store Chatbot** that acts as an intelligent virtual assistant, bridging the gap between a backend shoe inventory database and natural language user interactions.
The system features a 3-tier architecture, processing user queries to recommend shoes, check availability, and display results via an intuitive web interface.

---

## 📌 Project Overview

This project enhances **e-commerce user experience** and **retail automation** by providing instant, conversational access to product data.
The chatbot continuously listens for user input via the web frontend.

* If a user asks for a specific shoe (e.g., size, brand, color), the bot queries the database and returns **Matches**
* If the requested item is out of stock, the bot suggests **Alternatives**

The system seamlessly handles:

* Natural language query processing
* Live database inventory retrieval
* Dynamic user interface updates

---

## 🖼️ System Architecture

---

# 🛠️ Tech Stack Used

| Technology | Role / Purpose |
| --- | --- |
| Python / Flask | Backend Server & Logic |
| SQLite / MySQL | Inventory Database |
| HTML / CSS / JavaScript | Frontend Web Interface |
| NLP Libraries (NLTK/SpaCy) | Intent & Entity Extraction |
| JSON | Data Exchange Format |

---

# ⚙️ Working Principle

1. The user types a query (e.g., "Do you have black running shoes in size 10?") into the web interface.
2. The frontend sends this text to the Flask backend via an API call.
3. The backend extracts key features (brand, color, size, type) from the text.
4. If valid parameters are found:
* The server queries the inventory database.
* Matching shoe records are retrieved.


5. If no parameters are found or stock is empty:
* The bot returns a polite clarification or alternative suggestion.


6. The JSON response is sent back and displayed in the chat UI.

---

# 🔌 API Routes & Endpoints

## Frontend Routes

| Route | Methods | Purpose |
| --- | --- | --- |
| `/` | GET | Renders the main chat UI |
| `/about` | GET | Displays project information |

---

## Backend API

| Endpoint | Methods | Purpose |
| --- | --- | --- |
| `/chat` | POST | Processes user messages |
| `/api/inv` | GET | Fetches current stock levels |

---

# 💻 Features

* Natural language understanding
* Real-time inventory querying
* 3-tier web architecture
* Interactive chat UI
* Scalable database structure
* Fast response times

---

# 🧠 Flask Code Logic

The Flask backend performs the following core tasks:

* Initializes the server and connects to the database
* Listens for POST requests containing user messages
* Parses the message string to identify keywords
* Executes SQL queries based on extracted keywords
* Formats the query results into a conversational JSON response
* Sends the response back to the client

---

# 📊 Query Matching Logic

The system calculates relevance using a simple keyword extraction formula:

```text
Match_Score = (Matched_Keywords / Total_Search_Parameters) * 100

```

---

# 🚀 Installation Steps

1. Clone the repository to your local machine.
2. Navigate to the project directory in your terminal.
3. Install required Python packages:
`pip install -r requirements.txt`
4. Initialize the local database:
`python init_db.py`
5. Run the Flask application:
`python app.py`
6. Open a web browser and go to `http://127.0.0.1:5000/`.

---

# 📚 Required Libraries

```python
from flask import Flask, render_template, request, jsonify
import sqlite3

```

Install dependencies via `requirements.txt` using pip.

---

# 🔮 Future Improvements

* Integration with WhatsApp or Telegram
* Voice command recognition
* Machine Learning models for better intent classification
* User authentication and purchase history tracking
* Payment gateway integration
* Admin dashboard for inventory management

---

# 🎯 Applications

* E-commerce websites
* Customer support automation
* Retail inventory search
* Interactive product catalogs

---

# 👨‍💻 Author

**Muhammad Zulqarnain** BS Intelligent Systems & Robotics

---

# 📄 License

This project is open-source and free to use for educational purposes.
