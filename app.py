from flask import Flask, request, jsonify, session, send_from_directory
from flask_cors import CORS
import sqlite3
from textblob import TextBlob
import openai
import os
import json
import requests
from datetime import datetime

app = Flask(__name__)
CORS(app, supports_credentials=True)  # Allow credentials (cookies/session)
app.secret_key = 'qq1122qqww'  # Needed for session management

# Local Logic Configuration (No API required)

DATABASE = 'ecommerce.db'

# OpenRouter Configuration (Optional - for enhanced AI features)
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
openrouter_api_key = os.getenv('OPENROUTER_API_KEY', 'your-api-key-here')  # Replace with your actual key or use environment variable

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def save_chat_history(user_id, user_message, bot_response):
    """Save conversation to chat history database."""
    if user_id:
        db = get_db()
        db.execute('INSERT INTO chat_history (user_id, user_message, bot_response) VALUES (?, ?, ?)',
                  (user_id, user_message, bot_response))
        db.commit()

def get_chat_history(user_id, limit=20):
    """Retrieve recent chat history for a user."""
    if not user_id:
        return []
    db = get_db()
    history = db.execute(
        'SELECT * FROM chat_history WHERE user_id = ? ORDER BY timestamp DESC LIMIT ?',
        (user_id, limit)
    ).fetchall()
    return [dict(h) for h in history]

def detect_language(text):
    """Basic language detection using character patterns (no external API)."""
    try:
        if not text or len(text.strip()) < 3:
            return 'English'  # Default for short texts
        
        # Simple heuristic-based detection using common words/characters
        text_lower = text.lower()
        
        # Spanish indicators
        spanish_words = ['hola', 'cómo', 'estás', 'qué', 'por', 'favor', 'gracias', 'bien']
        if any(word in text_lower for word in spanish_words) or '¿' in text or 'ñ' in text_lower:
            print(f"🌐 Language Detection: '{text[:30]}...' -> Spanish")
            return 'Spanish'
        
        # French indicators
        french_words = ['bonjour', 'comment', 'allez-vous', 'merci', 'vous', 'oui', 'non']
        if any(word in text_lower for word in french_words) or 'ç' in text_lower or 'ê' in text_lower or 'î' in text_lower or 'ï' in text_lower:
            print(f"🌐 Language Detection: '{text[:30]}...' -> French")
            return 'French'
        
        # German indicators
        german_words = ['guten tag', 'wie geht', 'danke schön', 'bitte schön', 'auf wiedersehen']
        german_single_words = ['guten', 'danke', 'bitte', 'nicht', 'auch', 'sein', 'haben', 'werden', 'können', 'müssen']
        if any(word in text_lower for word in german_words) or \
           (any(word in text_lower.split() for word in german_single_words) and len(text_lower.split()) > 2) or \
           'ß' in text_lower or 'ä' in text_lower or 'ö' in text_lower or 'ü' in text_lower:
            print(f"🌐 Language Detection: '{text[:30]}...' -> German")
            return 'German'
        
        # Italian indicators
        italian_words = ['ciao', 'come', 'stai', 'grazie', 'per', 'favore', 'buongiorno']
        if any(word in text_lower for word in italian_words):
            print(f"🌐 Language Detection: '{text[:30]}...' -> Italian")
            return 'Italian'
        
        # Portuguese indicators
        portuguese_words = ['olá', 'como', 'está', 'obrigado', 'por', 'favor', 'sim', 'não']
        if any(word in text_lower for word in portuguese_words):
            print(f"🌐 Language Detection: '{text[:30]}...' -> Portuguese")
            return 'Portuguese'
        
        # Chinese indicators (basic check for Chinese characters)
        if any('\u4e00' <= char <= '\u9fff' for char in text):
            print(f"🌐 Language Detection: '{text[:30]}...' -> Chinese")
            return 'Chinese'
        
        # Japanese indicators (basic check for Japanese characters)
        if any('\u3040' <= char <= '\u309f' for char in text) or any('\u30a0' <= char <= '\u30ff' for char in text):
            print(f"🌐 Language Detection: '{text[:30]}...' -> Japanese")
            return 'Japanese'
        
        # Arabic indicators (basic check for Arabic characters)
        if any('\u0600' <= char <= '\u06ff' for char in text):
            print(f"🌐 Language Detection: '{text[:30]}...' -> Arabic")
            return 'Arabic'
        
        # Default to English
        print(f"🌐 Language Detection: '{text[:30]}...' -> English (default)")
        return 'English'
        
    except Exception as e:
        print(f"⚠️  Language detection error: {e}")
        return 'English'  # Safe fallback

def search_faq(question):
    """Search FAQ database for matching questions."""
    db = get_db()
    # Simple keyword matching
    keywords = [word for word in question.lower().split() if len(word) > 3]
    
    # Try exact match first
    faq = db.execute('SELECT * FROM faq WHERE LOWER(question) LIKE ?', (f'%{question.lower()}%',)).fetchone()
    if faq:
        return dict(faq)
    
    # Try keyword matching with scoring
    best_match = None
    best_score = 0
    
    all_faqs = db.execute('SELECT * FROM faq').fetchall()
    for faq_item in all_faqs:
        score = 0
        faq_question_lower = faq_item['question'].lower()
        faq_answer_lower = faq_item['answer'].lower()
        
        for keyword in keywords:
            if keyword in faq_question_lower:
                score += 3  # Higher weight for question matches
            if keyword in faq_answer_lower:
                score += 1
        
        if score > best_score:
            best_score = score
            best_match = faq_item
    
    # Return match only if we have a decent score
    if best_match and best_score >= 2:
        return dict(best_match)
    
    return None

def get_context_aware_response(message, user_id):
    """Get context from recent messages to improve responses."""
    if not user_id:
        return None
    
    history = get_chat_history(user_id, limit=5)
    if not history:
        return None
    
    # Check for follow-up questions
    msg_lower = message.lower()
    last_bot_response = history[0]['bot_response'].lower() if history else ''
    
    # Context patterns
    if any(word in msg_lower for word in ['price', 'cost', 'how much', 'expensive']):
        if 'product' in last_bot_response or any(p in last_bot_response for p in ['headphones', 'chair', 'watch']):
            return 'price_inquiry'
    
    if any(word in msg_lower for word in ['more', 'other', 'similar', 'alternatives']):
        if 'here are' in last_bot_response or 'matching' in last_bot_response:
            return 'request_more_products'
    
    return None

def get_recommendations(category, current_product_id):
    """Get 2 random recommendations from the same category."""
    db = get_db()
    products = db.execute('SELECT * FROM products WHERE category = ? AND id != ?', (category, current_product_id)).fetchall()
    import random
    if len(products) > 2:
        return random.sample(products, 2)
    return products

def analyze_sentiment(text):
    """Analyze the sentiment of the user's message."""
    analysis = TextBlob(text)
    # Polarity: -1 (negative) to 1 (positive)
    if analysis.sentiment.polarity < -0.3:
        return 'negative'
    elif analysis.sentiment.polarity > 0.3:
        return 'positive'
    return 'neutral'

def get_llm_intent(message, user_name):
    """Use OpenRouter to determine intent and search parameters."""
    try:
        print(f"DEBUG: Sending to OpenRouter: {message}")
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {openrouter_api_key}"
        }
        data = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": f"You are an intelligent e-commerce assistant for {user_name}. Analyze the user's message and return a JSON object with: 1. 'intent': one of [track_order, search_product, cancel_order, return_order, general]. 2. 'entity': the specific product name, category, or order ID. If the user wants to see 'all' or 'list everything', set this to 'all'. 3. 'price_filter': one of ['high', 'low', 'none']. Set to 'high' if the user asks for expensive/high-price items, 'low' for cheap/budget items. 4. 'min_price': number (if user specifies a range like '30 to 35', set min to 30). 5. 'max_price': number (if user specifies a range like '30 to 35', set max to 35). 6. 'response_hint': a short, friendly sentence acknowledging the request."},
                {"role": "user", "content": message}
            ],
            "response_format": {"type": "json_object"}
        }
        response = requests.post(OPENROUTER_URL, headers=headers, json=data, timeout=15)
        response.raise_for_status()
        result = response.json()['choices'][0]['message']['content']
        parsed_result = json.loads(result)
        print(f"DEBUG: OpenRouter Response: {parsed_result}")
        return parsed_result
    except Exception as e:
        print(f"OpenRouter LLM Error: {e}")
        return {"intent": "general", "entity": None}

def query_bot(message):
    msg = message.lower()
    db = get_db()
    user_id = session.get('user_id')
    user_name = session.get('user_name', 'User')
    
    # Feature 3: Multi-language Support - Detect language
    detected_lang = detect_language(message)
    if detected_lang != 'English':
        print(f"Detected language: {detected_lang}")
    
    # Feature 1: Conversation Context - Check context
    context = get_context_aware_response(message, user_id)
    
    # Sentiment Analysis Check
    sentiment = analyze_sentiment(message)
    if sentiment == 'negative':
        response_text = "I'm sorry to hear you're frustrated. 😔 Let me connect you with a human agent who can help you better. In the meantime, how else can I assist?"
        save_chat_history(user_id, message, response_text)
        return {"text": response_text}
    
    # General Greeting/Help
    if msg in ['hello', 'hi', 'hey', 'greetings'] or msg.startswith('hello ') or msg.startswith('hi ') or msg.startswith('hey '):
        response_text = f"Hello, {user_name}! I'm your E-Commerce Support Bot. How can I help you today?"
        save_chat_history(user_id, message, response_text)
        return {"text": response_text}
    elif 'help' in msg or ('what' in msg and 'do' in msg):
        capabilities = (
            "Here is what I can do for you:\n\n"
            "1️⃣ **Track Orders**: Ask 'Where is order ORD-1001?'\n"
            "2️⃣ **Search Products**: Ask 'Show me headphones' or 'Price of the chair'\n"
            "3️⃣ **Cancel Orders**: Type 'Cancel ORD-1003' (if processing)\n"
            "4️⃣ **Return Items**: Type 'Return ORD-1002' (if delivered)\n"
            "5️⃣ **Get Recommendations**: I suggest related items when you search!\n"
            "6️⃣ **View Chat History**: Type 'show my chat history'\n"
            "7️⃣ **Browse FAQs**: Ask questions like 'shipping options' or 'return policy'\n\n"
            "Try typing one of those examples to get started."
        )
        save_chat_history(user_id, message, capabilities)
        return {"text": capabilities}
    
    # Feature 4: Chat History - Show conversation history (Check BEFORE FAQ)
    if 'chat history' in msg or 'conversation history' in msg or 'previous messages' in msg:
        history = get_chat_history(user_id, limit=10)
        if not history:
            response_text = "You don't have any chat history yet. Start chatting with me!"
        else:
            response_text = f"📜 **Your Recent Chat History** (Last {len(history)} messages):\n\n"
            for i, h in enumerate(reversed(history), 1):
                timestamp = h['timestamp'][:16]  # Format: YYYY-MM-DD HH:MM
                response_text += f"{i}. **You:** {h['user_message'][:50]}...\n"
                response_text += f"   **Bot:** {h['bot_response'][:80]}...\n\n"
        save_chat_history(user_id, message, response_text)
        return {"text": response_text}

    # 1. Handle Order Tracking (Local Logic) - Check BEFORE FAQ
    import re
    order_match = re.search(r'ORD-\d+', msg)
    if order_match or ('order' in msg and any(word in msg for word in ['where', 'track', 'status', 'find'])):
        order_id = order_match.group(0).upper() if order_match else None
        if not order_id and 'order' in msg:
            response_text = "Please provide an Order ID (e.g., ORD-1001) so I can track it for you."
            save_chat_history(user_id, message, response_text)
            return {"text": response_text}
        
        if order_id:
            order = db.execute('SELECT * FROM orders WHERE id = ?', (order_id,)).fetchone()
            if order:
                response_text = f"Order {order['id']} is currently: **{order['status']}**. Total: ${order['total']}"
                save_chat_history(user_id, message, response_text)
                return {"text": response_text}
            else:
                response_text = f"I couldn't find order {order_id}. Please check the ID."
                save_chat_history(user_id, message, response_text)
                return {"text": response_text}
    
    # Feature 2: FAQ System - Check if question matches FAQ (AFTER order tracking)
    faq_result = search_faq(message)
    if faq_result:
        response_text = f"📋 **FAQ Answer:**\n\n{faq_result['answer']}"
        save_chat_history(user_id, message, response_text)
        return {"text": response_text}

    # 2. Handle Product Search (Local Logic)
    products = []
    
    # Keyword Search
    keywords = ['headphones', 'chair', 'watch', 'speaker', 'keyboard', 'mouse', 'monitor', 'camera', 'tablet', 'printer']
    found_keyword = None
    for kw in keywords:
        if kw in msg:
            found_keyword = kw
            break
            
    if found_keyword:
        term = f"%{found_keyword}%"
        products = db.execute('SELECT * FROM products WHERE name LIKE ? OR category LIKE ?', (term, term)).fetchall()
    elif 'list' in msg or 'everything' in msg or 'all' in msg:
        products = db.execute('SELECT * FROM products').fetchall()
    
    # Price Filtering/Sorting (Hard-coded Logic)
    if products:
        if 'high' in msg or 'expensive' in msg or 'premium' in msg:
            products = sorted(products, key=lambda x: x['price'], reverse=True)
        elif 'low' in msg or 'cheap' in msg or 'budget' in msg:
            products = sorted(products, key=lambda x: x['price'])
        
        # Price Range Extraction (Simple Regex)
        range_match = re.search(r'(\d+)\s*(?:to|-)\s*(\d+)', msg)
        if range_match:
            min_p, max_p = int(range_match.group(1)), int(range_match.group(2))
            products = [p for p in products if min_p <= p['price'] <= max_p]

        if products:
            display_products = products[:5]
            product_list = [{"name": p['name'], "price": p['price'], "image": p['image_url']} for p in display_products]
            response_text = f"Here are some items matching your request:"
            save_chat_history(user_id, message, response_text)
            return {"text": response_text, "products": product_list}

    # Fallback
    response_text = "I'm here to help with orders and products. How can I assist you today?"
    save_chat_history(user_id, message, response_text)
    return {"text": response_text}

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email', '').lower()
    db = get_db()
    user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    
    if user:
        session['user_id'] = user['id']
        session['user_name'] = user['name']
        return jsonify({'success': True, 'name': user['name']})
    else:
        # Auto-register new user for portfolio demo purposes
        name = data.get('name', 'User')
        db.execute('INSERT INTO users (name, email) VALUES (?,?)', (name, email))
        db.commit()
        new_user = db.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        session['user_id'] = new_user['id']
        session['user_name'] = new_user['name']
        return jsonify({'success': True, 'name': new_user['name']})

@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'success': True})

@app.route('/admin/stats', methods=['GET'])
def admin_stats():
    db = get_db()
    
    # Get Order Statistics
    total_orders = db.execute('SELECT COUNT(*) as count FROM orders').fetchone()['count']
    total_revenue = db.execute('SELECT SUM(total) as sum FROM orders').fetchone()['sum'] or 0
    active_users = db.execute('SELECT COUNT(*) as count FROM users').fetchone()['count']
    
    # Get Recent Orders
    recent_orders = db.execute('SELECT * FROM orders ORDER BY id DESC LIMIT 10').fetchall()
    
    return jsonify({
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'active_users': active_users,
        'recent_orders': [dict(order) for order in recent_orders]
    })

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/admin')
def admin():
    return send_from_directory('.', 'admin.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    print(f"DEBUG: Session data: {dict(session)}")  # Debug session
    result = query_bot(user_message)
    return jsonify(result)

@app.route('/chat/history', methods=['GET'])
def get_history():
    """API endpoint to retrieve user's chat history."""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not logged in'}), 401
    
    limit = request.args.get('limit', 20, type=int)
    history = get_chat_history(user_id, limit)
    return jsonify({'history': history})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
