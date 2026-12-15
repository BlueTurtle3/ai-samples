import json
import sqlite3

from agents.base import PaymentMethod

conn = sqlite3.connect("products.db")
cursor = conn.cursor()

# Create the products table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    productId TEXT,
    category TEXT,
    productName TEXT,
    brand TEXT,
    merchant TEXT,
    imgUrl TEXT,
    baseFare REAL,
    paymentMethods TEXT,
    shippingCost REAL,
    estimatedTax REAL,
    color TEXT,
    badge TEXT,
    deliveryEstimate TEXT,
    returnPolicy TEXT,
    liveUpdateAlert TEXT,
    stockLeft INTEGER,
    inStock INTEGER
)
""")

# 2. Insert sample rows
cursor.executemany(
    "INSERT INTO products (productId, category, productName, brand, merchant, imgUrl, baseFare, paymentMethods, shippingCost, estimatedTax, color, badge, deliveryEstimate, returnPolicy, liveUpdateAlert, stockLeft, inStock) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
    [
        ('nintendo-switch-2-target', 'Gaming console', 'Nintendo Switch 2 Console System (New, 2025/2026 Model) — New', 'Nintendo', 'Target', 'https://cdn.dekudeals.com/images/a20847ee7eb5d82cea7db280a2931d39f5751218/w540.jpg', 499.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['Black','Light Blue','Light Red']), 'BEST VALUE', '2 business days', '30 days return', 'Only 2 units left in the stock', 2, True),
        ('sony-ps5-slim-1tb-target', 'Gaming console', 'Sony PlayStation 5 Slim Console – 1TB', 'Sony', 'Amazon', 'https://storage.googleapis.com/images.pricecharting.com/17a410d2a20d912ccf504f775b6be051091231d6b033195d79813049a6d06de8/240.jpg', 649.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['White', 'Black']), 'TOP RATED', '2 business days', '30-day returns (extended through Jan 24, 2027 for holiday purchases)', 'Only 3 units left in the stock', 3, True),
        ('microsoft-xbox-series-x-1tb-gamestop', 'Gaming console', 'Microsoft Xbox Series X Console 1TB SSD', 'Microsoft', 'GameStop', 'https://storage.googleapis.com/images.pricecharting.com/afb6a91da12a6c653915ff9bb1ececb2a26aca42b5685682244a05a65678451e/240.jpg', 899.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 6.99, 0.0, json.dumps(['Carbon Black']), '4K GAMING', '1-3 business days', '15-day returns on new unopened items ($14.99 return shipping fee for consoles)', 'Only 4 units left in the stock', 4, True),
        ('lego-31151-walmart', 'Toys', 'LEGO Creator 3 in 1 T-Rex Dinosaur Set (31151)', 'LEGO', 'Walmart', 'https://cdn.rebrickable.com/media/sets/31151-1/140228.jpg', 59.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY]), 0.0, 0.0, json.dumps(['Black', 'White']), 'BEST VALUE', '2-5 business days', 'Free 90-day returns', 'Only 2 units left in the stock', 2, True),
        ('mattel-jch02-bestbuy', 'Toys', 'Jurassic World Rebirth Power Devour T-Rex Action Figure', 'Mattel', 'Best Buy', 'https://encrypted-tbn2.gstatic.com/shopping?q=tbn:ANd9GcSi61BlFJhCRkC0xrHqYEAim-r6gxLRT21sTIY9prSDbaY0PnSl8SQSEJbvjx3GjkaHbyF4UP-_wZY6NL8UzdlTIjEuOQU_euhoPA925x0e-WUgvImzs5CmEAUTC_zylRnEOGsI-mqXCK4&usqp=CAc', 52.95, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY]), 0.0, 0.0, json.dumps(['White', 'Black']), 'TOP RATED', '2-5 business days', '15-day return policy', 'Save $27 (was $80.79)', 15, True),
        ('schleich-41462-target', 'Toys', 'Schleich Large Dino Research Station Action Figure Playset', 'Schleich', 'Target', 'https://i.ebayimg.com/images/g/sy8AAOSwALlionsq/s-l500.jpg', 99.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY]), 0.0, 0.0, json.dumps(['Black', 'White']), 'FAN FAVORITE', '3-5 business days', 'Free 90-day returns', 'Only 4 units left in the stock', 4, True),
        ('apple-mba-13-m5-512', 'Laptops', 'Apple MacBook Air 13-inch Laptop (M5 Chip, 16GB RAM, 512GB SSD)', 'Apple', 'Best Buy', 'https://www.bhphotovideo.com/images/fb/apple_mba_m5_04_13_macbook_air_m5_1957213.jpg', 999.0, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY]), 0.0, 0.0, json.dumps(['Midnight', 'Sky Blue', 'Starlight', 'Silver']), 'TOP RATED', 'Free 2-5 business day shipping or store pickup', 'Extended holiday return through Jan 15, 2027', 'Save $300 off $1,299 list price', 19, True),
        ('hp-omnibook-x-flip-14-u7', 'Laptops', 'HP OmniBook X Flip 14" 2K Touchscreen 2-in-1 Laptop (Intel Core Ultra 7 256V, 16GB RAM, 512GB SSD)', 'HP', 'Newegg (Official HP Store)', 'https://c1.neweggimages.com/productimage/nb300/AJZDD2609220FTR8HA4.jpg', 999.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['Glacier Silver']), 'BEST 2-IN-1 VALUE', 'Free standard shipping (3-5 business days)', '30-day return policy', 'Only 3 units left in the stock', 3, True),
        ('lenovo-yoga-7i-16-oled', 'Laptops', 'Lenovo Yoga 7i 2-in-1 16" 2K OLED Touchscreen Laptop (Intel Core Ultra 7 355, 24GB RAM, 512GB SSD)', 'Lenovo', 'Best Buy', 'https://pisces.bbystatic.com/prescaled/500/500/image2/BestBuy_US/images/products/4c044006-cea9-4b97-b0d7-27ca77c526da.jpg', 1149.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['Luna Grey']), 'BEST DISPLAY', 'Free shipping by Wed, Dec 16', 'Extended holiday return through Jan 15, 2027', 'Save $500 off $1,649.99 list price', 12, True),
        ('opt-asus-zenbook-a14-x2-elite', 'Laptops', 'ASUS Zenbook A14 14-inch 2K OLED Laptop (Snapdragon X2 Elite, 16GB RAM, 512GB SSD)', 'ASUS', 'Best Buy', 'https://pisces.bbystatic.com/prescaled/500/500/image2/BestBuy_US/images/products/85a961a4-b16e-4177-a5de-41c3fbe4b50e.jpg', 899.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 5.0, 10.0, json.dumps(['Zabriskie Beige']), 'BEST VALUE', 'Next-day delivery (Free)', '15-day return window with no restocking fee', 'Save $450 off $1,349.99 comparable value', 14, True),
        ('opt-dell-xps-13-9350', 'Laptops', 'Dell XPS 13 9350 13.4-inch FHD+ Laptop (Intel Core Ultra 7 256V, 16GB RAM, 512GB SSD)', 'Dell', 'Newegg', 'https://c1.neweggimages.com/productimage/nb300/A8X5S2501070WK18H88.jpg', 1149.0, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 5.99, 10.0, json.dumps(['Graphite']), 'WINDOWS ULTRABOOK', '2-5 business days', 'Extended holiday returns until Jan 31 with free return shipping label on eligible items', 'Only 4 units left in the stock', 4, True),
        ('nintendo-switch-2-mkw', 'Gaming console', 'Nintendo Switch 2 + Mario Kart World Bundle', 'Nintendo', 'Target', 'https://storage.googleapis.com/images.pricecharting.com/cc4w5akbffac2dyo/240.jpg', 549.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['Black']), 'BEST VALUE', '1-3 business days or Same Day Pickup', '30-day electronics return window', 'Only 2 units left in the stock', 2, True),
        ('asus-rog-xbox-ally-512', 'Gaming console', 'ASUS ROG Xbox Ally 7-inch FHD 120Hz Gaming Handheld', 'ASUS', 'Best Buy', 'https://productimages.microcenter.com/0699729_937763.jpg', 599.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['White']), 'VERSATILE HANDHELD', 'Free shipping (4-7 business days or faster)', '15-day standard return window', 'Only 3 units left in the stock', 3, True),
        ('valve-steam-deck-oled-512', 'Gaming console', 'Valve Steam Deck OLED 512GB', 'Valve', 'Steam Store', 'https://clan.akamai.steamstatic.com/images//39049601/dde85f8c48964a1590664e2c3fa199020d5b3401.png', 789.0, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['Black']), 'TOP RATED OLED', '3-7 business days', '14-day hardware cancellation and return window from delivery (buyer pays return shipping).', 'Only 4 units left in the stock', 4, True),
        ('mattel-distortus-rex-31in', 'Toys', 'Jurassic World Rebirth Super Colossal Distortus Rex Dinosaur Figure, 31 Inch', 'Mattel', 'Walmart', 'https://images.mattel.net/image/upload/w_430,f_auto,c_scale/shop-us-prod/files/1e0a37cff4d744b7dfcbdb8fba9f4254bba922ac.jpg', 60.0, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['White', 'Black']), 'BEST VALUE', 'Free 2-day shipping', 'Free 90-day returns', 'Only 2 units left in the stock', 2, True),
        ('lego-77982-spinosaurus', 'Toys', 'LEGO Jurassic World Spinosaurus Dinosaur Escape (77982, 820 Pieces)', 'LEGO', 'Target', 'https://image-cdn.brickfact.com/set-images-fit-without-alpha/77982_1_fit.webp', 64.99, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['Black','White','Red','Blue']), 'TOP RATED', '3-5 business days', 'Free 90-day returns', 'Only 3 units left in the stock', 3, True),
        ('magnatiles-dino-world-40pc', 'Toys', 'MAGNA-TILES Dino World 40-Piece Magnetic Construction Set', 'MAGNA-TILES', 'Walmart', 'https://media.s-bol.com/ZGlPmNw6Ko6R/XwpgjA/550x471.jpg', 69.0, json.dumps([PaymentMethod.CREDIT_CARD, PaymentMethod.DEBIT_CARD, PaymentMethod.PAYPAL, PaymentMethod.APPLE_PAY, PaymentMethod.GOOGLE_PAY]), 0.0, 0.0, json.dumps(['Blue', 'Black', 'White', 'Yellow']), 'STEM FAVORITE', '2-5 business days', 'Free 90-day returns', 'Only 4 units left in the stock', 4, True),
    ],
)

conn.commit()
conn.close()
