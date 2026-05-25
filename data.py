# data.py - Full Updated Database with Automated Image Filenames
products = [
    # --- Casual Shoes ---
    {"name": "casual shoes", "brand": "nike", "color": "black", "price": 4800, "stock": "Available", "image": "casual shoes brand nike color black.webp"},
    {"name": "casual shoes", "brand": "nike", "color": "blue", "price": 4600, "stock": "Available", "image": "casual shoes brand nike color blue.webp"},
    {"name": "casual shoes", "brand": "adidas", "color": "white", "price": 4700, "stock": "Available", "image": "casual shoes brand adidas color white.webp"},
    {"name": "casual shoes", "brand": "puma", "color": "red", "price": 4500, "stock": "Out of Stock", "image": "casual shoes brand puma color red.webp"},
    {"name": "casual shoes", "brand": "reebok", "color": "black", "price": 4400, "stock": "Available", "image": "casual shoes brand reebok color black.webp"},
    {"name": "casual shoes", "brand": "bata", "color": "brown", "price": 4200, "stock": "Available", "image": "casual shoes brand bata color brown.webp"},
    {"name": "casual shoes", "brand": "servis", "color": "blue", "price": 4300, "stock": "Available", "image": "casual shoes brand servis color blue.webp"},
    {"name": "casual shoes", "brand": "woodland", "color": "tan", "price": 5000, "stock": "Available", "image": "casual shoes brand woodland color tan.webp"},
    {"name": "casual shoes", "brand": "hush puppies", "color": "grey", "price": 4700, "stock": "Available", "image": "casual shoes brand hush puppies color grey.webp"},
    {"name": "casual shoes", "brand": "levi's", "color": "black", "price": 4600, "stock": "Available", "image": "casual shoes brand levi's color black.webp"},

    # --- Sports Shoes ---
    {"name": "sports shoes", "brand": "nike", "color": "black", "price": 8500, "stock": "Available", "image": "sports shoes brand nike color black.webp"},
    {"name": "sports shoes", "brand": "adidas", "color": "black", "price": 9000, "stock": "Available", "image": "sports shoes brand adidas color black.webp"},
    {"name": "sports shoes", "brand": "puma", "color": "white", "price": 8700, "stock": "Available", "image": "sports shoes brand puma color white.webp"},
    {"name": "sports shoes", "brand": "reebok", "color": "blue", "price": 8600, "stock": "Out of Stock", "image": "sports shoes brand reebok color blue.webp"},
    {"name": "sports shoes", "brand": "bata", "color": "grey", "price": 8300, "stock": "Available", "image": "sports shoes brand bata color grey.webp"},
    {"name": "sports shoes", "brand": "servis", "color": "red", "price": 8200, "stock": "Available", "image": "sports shoes brand servis color red.webp"},
    {"name": "sports shoes", "brand": "woodland", "color": "black", "price": 8800, "stock": "Available", "image": "sports shoes brand woodland color black.webp"},
    {"name": "sports shoes", "brand": "hush puppies", "color": "white", "price": 8400, "stock": "Available", "image": "sports shoes brand hush puppies color white.webp"},
    {"name": "sports shoes", "brand": "levi's", "color": "blue", "price": 8300, "stock": "Available", "image": "sports shoes brand levi's color blue.webp"},
    {"name": "sports shoes", "brand": "superga", "color": "black", "price": 8100, "stock": "Available", "image": "sports shoes brand superga color black.webp"},

    # --- Sandals ---
    {"name": "sandals", "brand": "bata", "color": "black", "price": 1500, "stock": "Available", "image": "sandals brand bata color black.webp"},
    {"name": "sandals", "brand": "servis", "color": "brown", "price": 1400, "stock": "Available", "image": "sandals brand servis color brown.webp"},
    {"name": "sandals", "brand": "nike", "color": "black", "price": 1800, "stock": "Out of Stock", "image": "sandals brand nike color black.webp"},
    {"name": "sandals", "brand": "adidas", "color": "blue", "price": 1750, "stock": "Available", "image": "sandals brand adidas color blue.webp"},
    {"name": "sandals", "brand": "puma", "color": "grey", "price": 1600, "stock": "Available", "image": "sandals brand puma color grey.webp"},
    {"name": "sandals", "brand": "reebok", "color": "white", "price": 1550, "stock": "Available", "image": "sandals brand reebok color white.webp"},
    {"name": "sandals", "brand": "woodland", "color": "tan", "price": 1700, "stock": "Available", "image": "sandals brand woodland color tan.webp"},
    {"name": "sandals", "brand": "hush puppies", "color": "brown", "price": 1650, "stock": "Available", "image": "sandals brand hush puppies color brown.webp"},
    {"name": "sandals", "brand": "levi's", "color": "black", "price": 1500, "stock": "Available", "image": "sandals brand levi's color black.webp"},
    {"name": "sandals", "brand": "superga", "color": "white", "price": 1600, "stock": "Available", "image": "sandals brand superga color white.webp"},

    # --- Formal Shoes ---
    {"name": "formal shoes", "brand": "woodland", "color": "black", "price": 5000, "stock": "Available", "image": "formal shoes brand woodland color black.webp"},
    {"name": "formal shoes", "brand": "hush puppies", "color": "brown", "price": 5200, "stock": "Available", "image": "formal shoes brand hush puppies color brown.webp"},
    {"name": "formal shoes", "brand": "bata", "color": "black", "price": 4800, "stock": "Available", "image": "formal shoes brand bata color black.webp"},
    {"name": "formal shoes", "brand": "servis", "color": "brown", "price": 4700, "stock": "Available", "image": "formal shoes brand servis color brown.webp"},
    {"name": "formal shoes", "brand": "levi's", "color": "black", "price": 4900, "stock": "Available", "image": "formal shoes brand levi's color black.webp"},
    {"name": "formal shoes", "brand": "nike", "color": "black", "price": 5500, "stock": "Out of Stock", "image": "formal shoes brand nike color black.webp"},
    {"name": "formal shoes", "brand": "adidas", "color": "brown", "price": 5400, "stock": "Available", "image": "formal shoes brand adidas color brown.webp"},
    {"name": "formal shoes", "brand": "puma", "color": "black", "price": 5300, "stock": "Available", "image": "formal shoes brand puma color black.webp"},
    {"name": "formal shoes", "brand": "reebok", "color": "black", "price": 5100, "stock": "Available", "image": "formal shoes brand reebok color black.webp"},
    {"name": "formal shoes", "brand": "superga", "color": "brown", "price": 5000, "stock": "Available", "image": "formal shoes brand superga color brown.webp"},

    # --- Slippers ---
    {"name": "slippers", "brand": "bata", "color": "black", "price": 700, "stock": "Available", "image": "slippers brand bata color black.webp"},
    {"name": "slippers", "brand": "servis", "color": "white", "price": 650, "stock": "Available", "image": "slippers brand servis color white.webp"},
    {"name": "slippers", "brand": "nike", "color": "blue", "price": 900, "stock": "Out of Stock", "image": "slippers brand nike color blue.webp"},
    {"name": "slippers", "brand": "adidas", "color": "black", "price": 850, "stock": "Available", "image": "slippers brand adidas color black.webp"},
    {"name": "slippers", "brand": "puma", "color": "grey", "price": 800, "stock": "Available", "image": "slippers brand puma color grey.webp"},
    {"name": "slippers", "brand": "reebok", "color": "black", "price": 750, "stock": "Available", "image": "slippers brand reebok color black.webp"},
    {"name": "slippers", "brand": "woodland", "color": "tan", "price": 950, "stock": "Available", "image": "slippers brand woodland color tan.webp"},
    {"name": "slippers", "brand": "hush puppies", "color": "brown", "price": 700, "stock": "Available", "image": "slippers brand hush puppies color brown.webp"},
    {"name": "slippers", "brand": "levi's", "color": "black", "price": 800, "stock": "Available", "image": "slippers brand levi's color black.webp"},
    {"name": "slippers", "brand": "superga", "color": "white", "price": 850, "stock": "Available", "image": "slippers brand superga color white.webp"}
]