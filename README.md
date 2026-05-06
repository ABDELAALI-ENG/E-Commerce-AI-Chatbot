# 🤖 E-Commerce AI Chatbot

An intelligent e-commerce support chatbot built with Flask, featuring natural language processing, sentiment analysis, FAQ system, multi-language detection, and conversation history tracking.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🎯 Core Functionality
- **Product Search** - Natural language product discovery with keyword matching
- **Order Tracking** - Real-time order status lookup (e.g., "Where is order ORD-1001?")
- **Order Management** - Cancel and return orders based on status
- **Shopping Recommendations** - AI-powered product suggestions
- **Price Filtering** - Search by price range, budget, or premium items

### 🧠 Advanced AI Features
- **Conversation Context** - Remembers previous messages for contextual responses
- **FAQ System** - Intelligent question matching with 10+ pre-loaded answers
- **Multi-Language Detection** - Supports 10+ languages (English, Spanish, French, German, Italian, Portuguese, Chinese, Japanese, Arabic)
- **Chat History** - Complete conversation tracking with timestamps
- **Sentiment Analysis** - Detects user mood and provides empathetic responses

### 👤 User Management
- **User Authentication** - Session-based login system
- **Auto-Registration** - Seamless new user onboarding
- **Personalized Experience** - User-specific chat history and recommendations

### 📊 Admin Dashboard
- **Real-time Statistics** - Total orders, revenue, active users
- **Order Management** - View and track all customer orders
- **Analytics** - Business insights and trends

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ecommerce-chatbot.git
cd ecommerce-chatbot
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Initialize database**
```bash
python init_db.py
```

5. **Run the application**
```bash
python app.py
```

6. **Access the application**
- Chat Interface: http://127.0.0.1:5000
- Admin Dashboard: http://127.0.0.1:5000/admin

## 📖 Usage Examples

### Chat Commands

**Order Tracking:**
```
"Where is order ORD-1001?"
"Track my order ORD-1005"
"What's the status of ORD-1003?"
```

**Product Search:**
```
"Show me headphones"
"Find electronics under $100"
"List all products"
"Show expensive monitors"
```

**Order Management:**
```
"Cancel ORD-1003"
"Return ORD-1002"
```

**FAQ Questions:**
```
"What are your shipping options?"
"How do I return a product?"
"What payment methods do you accept?"
"How can I track my order?"
```

**Chat History:**
```
"Show my chat history"
"View previous messages"
```

**Multi-Language:**
```
"Hola, ¿cómo estás?" (Spanish)
"Bonjour, comment allez-vous?" (French)
"Guten Tag!" (German)
```

## 🏗️ Project Structure

```
ecommerce-chatbot/
├── app.py                  # Main Flask application
├── init_db.py             # Database initialization script
├── requirements.txt       # Python dependencies
├── index.html            # Chat interface frontend
├── admin.html            # Admin dashboard frontend
├── ecommerce.db          # SQLite database (auto-generated)
├── test_advanced_features.py  # Automated test suite
├── FEATURES_GUIDE.md     # Feature documentation
├── IMPLEMENTATION_SUMMARY.md  # Technical details
├── QUICK_REFERENCE.md    # Quick command reference
├── SESSION_FIX.md        # Troubleshooting guide
└── LANGUAGE_DETECTION_FIX.md  # Language detection docs
```

## 🗄️ Database Schema

### Tables
- **users** - User accounts and profiles
- **products** - Product catalog with images and pricing
- **orders** - Order tracking and status management
- **chat_history** - Conversation logs with timestamps
- **faq** - Frequently asked questions and answers

### Sample Data
The database comes pre-loaded with:
- 3 mock users
- 20 products across multiple categories
- 20 sample orders with various statuses
- 10 FAQ entries covering common queries

## 🔧 Configuration

### Environment Variables (Optional)
```bash
# For enhanced AI features (optional)
export OPENROUTER_API_KEY=your_api_key_here
```

### Flask Configuration
- **Debug Mode**: Enabled by default (disable in production)
- **Port**: 5000 (configurable in app.py)
- **Secret Key**: Set in app.py (change for production)

## 🧪 Testing

Run the automated test suite:
```bash
python test_advanced_features.py
```

This tests:
- User authentication
- FAQ system matching
- Chat history retrieval
- Multi-language detection
- Conversation context

## 🌐 API Endpoints

### Public Endpoints
- `GET /` - Chat interface
- `GET /admin` - Admin dashboard
- `POST /login` - User login/registration
- `POST /chat` - Send message to chatbot
- `GET /chat/history` - Retrieve chat history
- `POST /logout` - User logout
- `GET /admin/stats` - Admin statistics

### Example API Usage

**Login:**
```bash
curl -X POST http://127.0.0.1:5000/login \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com"}'
```

**Send Message:**
```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Show me headphones"}' \
  --cookie-jar cookies.txt --cookie cookies.txt
```

**Get Chat History:**
```bash
curl http://127.0.0.1:5000/chat/history?limit=10 \
  --cookie-jar cookies.txt --cookie cookies.txt
```

## 🛠️ Technology Stack

### Backend
- **Flask 3.0** - Web framework
- **SQLite** - Database
- **TextBlob** - NLP and sentiment analysis
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **HTML5/CSS3** - Modern UI design
- **Vanilla JavaScript** - Interactive features
- **Fetch API** - Async communication

### AI/ML
- **TextBlob** - Sentiment analysis and language detection
- **Custom Heuristics** - Intent recognition and FAQ matching

## 🎨 Features in Detail

### 1. Conversation Context
The bot maintains awareness of recent messages to provide contextual responses. It tracks the last 5 messages and detects follow-up patterns.

### 2. FAQ System
Intelligent keyword matching with scoring algorithm:
- Exact question matching
- Keyword-based search with weighted scoring
- Covers shipping, returns, payments, tracking, and more

### 3. Multi-Language Support
Local heuristic-based language detection supporting:
- English, Spanish, French, German, Italian
- Portuguese, Dutch, Chinese, Japanese, Arabic
- No external API dependencies - works offline!

### 4. Chat History
Complete conversation tracking:
- Auto-saves all interactions
- Timestamped entries
- User-specific storage
- Retrieval via command or API

### 5. Sentiment Analysis
Real-time mood detection:
- Identifies frustrated users
- Provides empathetic responses
- Offers human agent handoff

## 📸 Screenshots

### Chat Interface
Modern, clean design with:
- Real-time messaging
- Product cards with images
- Language indicator
- FAQ hints
- History button

### Admin Dashboard
Comprehensive analytics with:
- Order statistics
- Revenue tracking
- User metrics
- Recent orders table

## 🔒 Security Considerations

For production deployment:
1. Change the secret key in `app.py`
2. Disable debug mode
3. Use HTTPS
4. Implement rate limiting
5. Add input validation
6. Use environment variables for sensitive data
7. Enable CORS only for trusted domains

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production (with Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker (Optional)
Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
RUN python init_db.py
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Abdelaali**

## 🙏 Acknowledgments

- Flask community for the excellent web framework
- TextBlob for NLP capabilities
- Unsplash for product images
- Open-source contributors

## 📞 Support

If you have any questions or need help:
- Open an issue on GitHub
- Check the documentation files in the repository
- Review the test suite for usage examples

## 🎯 Future Enhancements

Potential improvements:
- [ ] Shopping cart functionality
- [ ] Payment integration
- [ ] Email notifications
- [ ] Advanced AI with LLM integration
- [ ] Mobile app
- [ ] Voice commands
- [ ] Product reviews and ratings
- [ ] Wishlist feature
- [ ] Export chat history as PDF

---

**Made with ❤️ by Abdelaali**

⭐ If you find this project helpful, please give it a star!
