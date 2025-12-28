# NammaGuide - Chennai Local Guide AI

A hyperlocal AI assistant that understands Chennai city culture, slang, food habits, and traffic patterns. Built to demonstrate context-driven AI using a single knowledge file.

## Features

🍴 **Local Food Guide**
- Evening snack recommendations
- Street food locations
- Chennai food habits

🚗 **Traffic Intelligence** 
- Peak hour timings
- Route-specific advice
- Local transport options

💬 **Slang Translator**
- Chennai Tanglish meanings
- Local expressions
- Cultural context

## Quick Start

### Command Line Interface
```bash
python nammaguide.py
```

### Web Interface
```bash
pip install -r requirements.txt
python app.py
```
Then open http://localhost:5000

## Example Conversations

**Food Query:**
```
User: "Evening snack enna sapdalam?"
Guide: "Machan, bajji bonda semma choice! 😄"
```

**Traffic Query:**
```
User: "Guindy to Tambaram traffic eppadi?"
Guide: "Peak time na train better option da! GST Road la stuck agiduven 🚂"
```

**Slang Query:**
```
User: "Semma means what?"
Guide: "'Semma' means awesome, excellent, super da! 😊"
```

## Architecture

- **Knowledge Base**: `.kiro/product.md` - Single source of truth
- **Core Logic**: `nammaguide.py` - Context-driven responses
- **Web Interface**: `app.py` + `templates/` - Flask web app

## Key Principles

1. **Context-Only Responses** - No general knowledge, only from product.md
2. **Authentic Tanglish** - Natural Chennai local language
3. **Hyperlocal Focus** - Chennai-specific advice only
4. **Conversational Tone** - Friend-to-friend communication style

## Project Theme
"The Local Guide" - Demonstrating how custom context files can teach AI to behave like a hyperlocal expert without model training.