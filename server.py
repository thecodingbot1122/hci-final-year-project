from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import json
import random
import re
from data import products  # Ensure data.py is in the same folder

# server.py ke andar is line ko dhoondein aur update karein:
app = Flask(__name__, static_folder='shoes')
CORS(app)

# Default initialization to prevent NameError crashes if files are missing
model = None
vectorizer = None
intents = {"intents": []}

# Load AI Assets
try:
    model = pickle.load(open("chatbot_model.pkl", "rb"))
    vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
    with open("intents of chatbot.json") as f:
        intents = json.load(f)
except Exception as e:
    print(f"⚠️ Error loading AI assets: {e}")
    print("Ensure chatbot_model.pkl, vectorizer.pkl, and intents of chatbot.json exist.")

def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9\s]', '', text.lower())

def get_response(tag):
    for intent in intents.get("intents", []):
        if intent["tag"] == tag:
            return random.choice(intent["responses"])
    return "Sorry, I didn't understand that."

def detect_price_condition(user_input):
    user_input = user_input.lower().replace("k", "000")
    match = re.search(r"(under|above|less than|more than|below)\s*(\d+)", user_input)
    if match:
        condition = match.group(1)
        value = int(match.group(2))
        op = "under" if condition in ["under", "less than", "below"] else "above"
        return {"operator": op, "value": value}
    return None

def detect_product(user_input):
    for keyword in ["casual shoes", "sports shoes", "sandals", "formal shoes", "slippers"]:
        if keyword in user_input.lower(): 
            return keyword
    return None

def detect_brand(user_input):
    brands = ["nike", "adidas", "puma", "reebok", "bata", "servis", "hush puppies", "woodland", "levi's", "superga"]
    cleaned_input = user_input.lower()
    for brand in brands:
        if brand in cleaned_input: 
            return brand
    return None

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json or {}  # Fix: Default to empty dict if request is None
    raw_input = data.get("message", "")
    
    cleaned_input = clean_text(raw_input)
    
    # Check if the user is directly checking out via frontend button
    if raw_input.strip().lower() == "checkout":
        tag = "checkout"
    else:
        try:
            user_vector = vectorizer.transform([cleaned_input])
            # Fix: Cast numpy type to str to prevent jsonify serialization error
            tag = str(model.predict(user_vector)[0]) 
        except Exception:
            tag = "fallback"

    bot_reply = get_response(tag)
    found_products = []
    tracking_id = None
    
    # Filter products for search queries
    if tag == "product_search" or tag == "add_to_cart":
        prod_type = detect_product(raw_input)
        brand = detect_brand(raw_input)
        price_cond = detect_price_condition(raw_input)
        
        # If user searches broadly, show matched results. If nothing specific, don't dump entire array
        if prod_type or brand or price_cond:
            for p in products:
                if prod_type and prod_type not in p["name"].lower(): continue
                if brand and brand != p.get("brand", "").lower(): continue
                if price_cond:
                    if price_cond["operator"] == "under" and not (p["price"] <= price_cond["value"]): continue
                    if price_cond["operator"] == "above" and not (p["price"] >= price_cond["value"]): continue
                found_products.append(p)
            
    # Generate Tracking ID for checkout
    if tag == "checkout":
        tracking_id = random.randint(100000, 999999)
        bot_reply = f"Thank you for shopping with us! Your order has been processed. Your 6-digit tracking ID is: {tracking_id}. Keep it safe to track your parcel."

    return jsonify({
        "tag": tag,
        "reply": bot_reply,
        "products": found_products,
        "tracking_id": tracking_id
    })

if __name__ == '__main__':
    print("🚀 Server running on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)