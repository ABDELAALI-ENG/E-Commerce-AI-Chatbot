import sqlite3

def init_db():
    # Delete existing database to ensure clean schema
    import os
    if os.path.exists('ecommerce.db'):
        os.remove('ecommerce.db')
        
    conn = sqlite3.connect('ecommerce.db')
    c = conn.cursor()
    
    # Create Users Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    ''')

    # Insert Mock Users
    users = [
        ('Abdelaali', 'abdelaali@example.com'),
        ('Alice Johnson', 'alice@example.com'),
        ('Bob Smith', 'bob@example.com')
    ]
    c.executemany('INSERT OR IGNORE INTO users (name, email) VALUES (?,?)', users)

    # Create Products Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            description TEXT,
            image_url TEXT
        )
    ''')
    
    # Create Orders Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id TEXT PRIMARY KEY,
            customer_name TEXT,
            status TEXT,
            total REAL,
            can_cancel BOOLEAN DEFAULT 1,
            can_return BOOLEAN DEFAULT 0
        )
    ''')
    
    # Create Chat History Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            user_message TEXT,
            bot_response TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Create FAQ Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS faq (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT UNIQUE,
            answer TEXT,
            category TEXT
        )
    ''')
    
    # Insert Mock Products (Expanded Catalog)
    products = [
        (1, 'Ultra-Modern Headphones', 'Electronics', 299.99, 'Noise-cancelling wireless headphones with 40h battery.', 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80'),
        (2, 'Smart Watch Pro', 'Electronics', 199.50, 'Fitness tracking and health monitoring smartwatch.', 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80'),
        (3, 'Ergonomic Office Chair', 'Furniture', 450.00, 'High-back mesh chair with lumbar support.', 'https://images.unsplash.com/photo-1505843490538-5133c6c7d0e1?w=500&q=80'),
        (4, 'Mechanical Keyboard', 'Electronics', 120.00, 'RGB backlit mechanical keyboard with blue switches.', 'https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?w=500&q=80'),
        (5, 'Minimalist Desk Lamp', 'Furniture', 45.99, 'LED desk lamp with adjustable brightness and color temp.', 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=500&q=80'),
        (6, '4K Ultra HD Monitor', 'Electronics', 349.99, '27-inch IPS display with 144Hz refresh rate.', 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&q=80'),
        (7, 'Wireless Gaming Mouse', 'Electronics', 79.99, 'High-precision sensor with customizable RGB lighting.', 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500&q=80'),
        (8, 'Standing Desk Converter', 'Furniture', 220.00, 'Adjustable height desk riser for healthier working.', 'https://images.unsplash.com/photo-1595515106969-1ce29566ff1c?w=500&q=80'),
        (9, 'USB-C Hub Adapter', 'Electronics', 35.50, '7-in-1 multiport adapter for laptops.', 'https://images.unsplash.com/photo-1625842268584-8f3296236761?w=500&q=80'),
        (10, 'Noise-Machine White Noise', 'Home', 29.99, 'Sound machine for better sleep and focus.', 'https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=500&q=80'),
        (11, 'Smart Home Speaker', 'Electronics', 89.99, 'Voice-controlled speaker with premium sound.', 'https://images.unsplash.com/photo-1543512214-318c77a07298?w=500&q=80'),
        (12, 'Leather Laptop Bag', 'Accessories', 110.00, 'Professional 15-inch laptop briefcase.', 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=500&q=80'),
        (13, 'Portable SSD 1TB', 'Electronics', 105.00, 'High-speed external storage for creatives.', 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=500&q=80'),
        (14, 'Webcam 1080p', 'Electronics', 65.00, 'Full HD webcam with built-in microphone.', 'https://images.unsplash.com/photo-1587826080692-f439cd0b70da?w=500&q=80'),
        (15, 'Desk Organizer Set', 'Furniture', 24.99, 'Bamboo organizer for office supplies.', 'https://images.unsplash.com/photo-1502005229762-cf1b2da7c5d6?w=500&q=80'),
        (16, 'Bluetooth Earbuds', 'Electronics', 59.99, 'Compact wireless earbuds with charging case.', 'https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&q=80'),
        (17, 'Smart Light Bulbs', 'Home', 19.99, 'Wi-Fi enabled color-changing LED bulbs.', 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=500&q=80'),
        (18, 'Yoga Mat Premium', 'Fitness', 32.00, 'Non-slip exercise mat with carrying strap.', 'https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=500&q=80'),
        (19, 'Water Bottle Smart', 'Fitness', 28.50, 'Hydration tracking bottle with app sync.', 'https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=500&q=80'),
        (20, 'Backpack Anti-Theft', 'Accessories', 49.99, 'Water-resistant backpack with USB charging port.', 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=500&q=80')
    ]
    c.executemany('INSERT OR IGNORE INTO products VALUES (?,?,?,?,?,?)', products)
    
    # Insert Mock Orders (Expanded History)
    orders = [
        ('ORD-1001', 'Alice Johnson', 'Shipped', 499.49, 0, 1),
        ('ORD-1002', 'Bob Smith', 'Delivered', 120.00, 0, 1),
        ('ORD-1003', 'Charlie Brown', 'Processing', 45.99, 1, 0),
        ('ORD-1004', 'Diana Prince', 'Cancelled', 199.50, 0, 0),
        ('ORD-1005', 'Evan Wright', 'Delivered', 349.99, 0, 1),
        ('ORD-1006', 'Fiona Green', 'Shipped', 79.99, 0, 1),
        ('ORD-1007', 'George King', 'Processing', 220.00, 1, 0),
        ('ORD-1008', 'Hannah Lee', 'Delivered', 35.50, 0, 1),
        ('ORD-1009', 'Ian Scott', 'Returned', 29.99, 0, 0),
        ('ORD-1010', 'Julia Adams', 'Shipped', 89.99, 0, 1),
        ('ORD-1011', 'Kevin Hall', 'Delivered', 110.00, 0, 1),
        ('ORD-1012', 'Laura Nelson', 'Processing', 105.00, 1, 0),
        ('ORD-1013', 'Mike Carter', 'Shipped', 65.00, 0, 1),
        ('ORD-1014', 'Nina Perez', 'Delivered', 24.99, 0, 1),
        ('ORD-1015', 'Oscar Rivera', 'Cancelled', 59.99, 0, 0),
        ('ORD-1016', 'Paula Torres', 'Shipped', 19.99, 0, 1),
        ('ORD-1017', 'Quinn Mitchell', 'Delivered', 32.00, 0, 1),
        ('ORD-1018', 'Ryan Campbell', 'Processing', 28.50, 1, 0),
        ('ORD-1019', 'Sophia Evans', 'Shipped', 49.99, 0, 1),
        ('ORD-1020', 'Thomas Roberts', 'Delivered', 450.00, 0, 1)
    ]
    c.executemany('INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?,?)', orders)
    
    # Insert FAQ Data
    faqs = [
        ('What are your shipping options?', 'We offer standard shipping (5-7 business days), express shipping (2-3 business days), and overnight delivery. Standard shipping is free for orders over $50.', 'shipping'),
        ('How do I return a product?', 'You can return products within 30 days of delivery. Go to your order history, select the order, and click "Return Item". We\'ll provide a prepaid shipping label.', 'returns'),
        ('What payment methods do you accept?', 'We accept all major credit cards (Visa, MasterCard, American Express), PayPal, Apple Pay, and Google Pay.', 'payment'),
        ('How can I track my order?', 'Once your order ships, you\'ll receive a tracking number via email. You can also ask me "Where is order ORD-XXXX?" to get real-time updates.', 'tracking'),
        ('Do you offer international shipping?', 'Yes, we ship to over 50 countries worldwide. International shipping rates vary by location and typically take 10-15 business days.', 'shipping'),
        ('What is your refund policy?', 'Refunds are processed within 5-7 business days after we receive the returned item. The refund will be credited to your original payment method.', 'returns'),
        ('How do I cancel my order?', 'You can cancel orders that are still in "Processing" status. Simply type "Cancel ORD-XXXX" or contact our support team.', 'orders'),
        ('Are there any discounts available?', 'Sign up for our newsletter to receive exclusive discounts! We also offer seasonal sales and bundle deals on selected products.', 'promotions'),
        ('How do I contact customer support?', 'You can reach us 24/7 through this chat, email at support@ecommerce.com, or call 1-800-SUPPORT.', 'support'),
        ('Do you have a physical store?', 'We are an online-only retailer, which allows us to offer competitive prices and a wider selection of products.', 'general')
    ]
    c.executemany('INSERT OR IGNORE INTO faq (question, answer, category) VALUES (?,?,?)', faqs)
    
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized with mock data.")
