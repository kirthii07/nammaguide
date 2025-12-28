# NammaGuide Development Guide

## Project Structure

```
nammaguide/
├── .kiro/
│   └── product.md          # Knowledge base (single source of truth)
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.jsx        # Main React component
│   │   ├── index.css      # Styles
│   │   └── main.jsx       # React entry point
│   ├── package.json       # Frontend dependencies
│   └── vite.config.js     # Vite configuration
├── templates/
│   └── index.html         # Flask template (legacy)
├── app.py                 # Flask backend API
├── nammaguide.py          # Core AI logic
├── requirements.txt       # Python dependencies
└── start.bat             # Windows startup script
```

## Running the Application

### Option 1: React Frontend + Flask Backend (Recommended)

**Terminal 1 - Backend:**
```bash
pip install -r requirements.txt
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install
npm run dev
```

- Backend: http://localhost:5000
- Frontend: http://localhost:3000

### Option 2: Flask Only (Simple)
```bash
pip install -r requirements.txt
python app.py
```
Visit: http://localhost:5000

### Option 3: Command Line Interface
```bash
python nammaguide.py
```

## Features

### Modern React Frontend
- **Responsive Design**: Works on desktop and mobile
- **Real-time Chat**: Smooth messaging experience
- **Quick Actions**: One-click buttons for common queries
- **Example Queries**: Clickable examples to get started
- **Loading States**: Visual feedback during API calls
- **Auto-scroll**: Messages automatically scroll to bottom

### Flask API Backend
- **RESTful Endpoints**: Clean API structure
- **CORS Support**: Works with React frontend
- **Error Handling**: Graceful error responses
- **Context-driven**: Uses only knowledge from product.md

### Core AI Logic
- **Knowledge Base**: Single source of truth in `.kiro/product.md`
- **Slang Translation**: Chennai Tanglish meanings
- **Food Recommendations**: Local evening snacks
- **Traffic Intelligence**: Route-specific advice
- **Authentic Responses**: Natural Chennai local language

## API Endpoints

### POST /chat
Chat with NammaGuide
```json
{
  "message": "Evening snack enna sapdalam?"
}
```

### GET /api/slang/{term}
Get slang translation
```
/api/slang/semma
```

### GET /api/food?query={query}
Get food recommendations
```
/api/food?query=evening snacks
```

### GET /api/traffic?route={route}
Get traffic information
```
/api/traffic?route=guindy to tambaram
```

## Customization

### Adding New Knowledge
Edit `.kiro/product.md` to add:
- New slang terms
- Food recommendations
- Traffic routes
- Cultural context

### Styling Changes
Edit `frontend/src/index.css` for:
- Colors and themes
- Layout adjustments
- Responsive breakpoints

### New Features
1. Add logic to `nammaguide.py`
2. Create API endpoint in `app.py`
3. Update React frontend in `frontend/src/App.jsx`

## Deployment

### Local Development
Use the development setup above

### Production Build
```bash
cd frontend
npm run build
```

### Docker (Optional)
Create Dockerfile for containerized deployment

## Troubleshooting

### Common Issues

**Port Already in Use:**
```bash
# Kill process on port 5000
taskkill /F /PID (netstat -ano | findstr :5000)
```

**CORS Errors:**
- Ensure Flask-CORS is installed
- Check proxy settings in vite.config.js

**Module Not Found:**
```bash
pip install -r requirements.txt
cd frontend && npm install
```

**React Build Issues:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```