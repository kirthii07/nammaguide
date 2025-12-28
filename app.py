#!/usr/bin/env python3
"""
NammaGuide Web Interface
Flask web app for the Chennai Local Guide AI
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from nammaguide import NammaGuide

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend
guide = NammaGuide()

@app.route('/')
def index():
    """Main page with chat interface."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages."""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'response': 'Enna da, something sollu! 😄'})
        
        response = guide.chat(user_message)
        return jsonify({'response': response})
        
    except Exception as e:
        return jsonify({'response': f'Sorry da, technical problem! {str(e)} 😅'})

@app.route('/api/slang/<term>')
def get_slang(term):
    """API endpoint for slang translation."""
    response = guide.translate_slang(term)
    return jsonify({'term': term, 'translation': response})

@app.route('/api/food')
def get_food_recommendations():
    """API endpoint for food recommendations."""
    query = request.args.get('query', 'evening snacks')
    response = guide.recommend_food(query)
    return jsonify({'query': query, 'recommendation': response})

@app.route('/api/traffic')
def get_traffic_info():
    """API endpoint for traffic information."""
    route = request.args.get('route', 'general')
    response = guide.estimate_traffic(route)
    return jsonify({'route': route, 'traffic_info': response})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)