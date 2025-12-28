#!/usr/bin/env python3
"""
NammaGuide - Chennai Local Guide AI
A context-driven AI that understands Chennai culture, slang, and local patterns.
"""

import os
import re
from typing import Dict, List, Optional

class NammaGuide:
    def __init__(self):
        self.knowledge_base = self._load_knowledge_base()
        self.slang_dict = self._extract_slang_dictionary()
        self.food_info = self._extract_food_info()
        self.traffic_info = self._extract_traffic_info()
    
    def _load_knowledge_base(self) -> str:
        """Load the product.md file as the single source of truth."""
        try:
            with open('.kiro/product.md', 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return "Knowledge base not found. Please ensure .kiro/product.md exists."
    
    def _extract_slang_dictionary(self) -> Dict[str, str]:
        """Extract slang terms and meanings from knowledge base."""
        slang_dict = {}
        lines = self.knowledge_base.split('\n')
        in_slang_section = False
        
        for line in lines:
            if "## Chennai Local Slang Dictionary" in line:
                in_slang_section = True
                continue
            elif line.startswith("## ") and in_slang_section:
                break
            elif in_slang_section and line.startswith("- **"):
                # Extract slang term and meaning
                match = re.match(r'- \*\*(.*?)\*\* - (.*)', line)
                if match:
                    term = match.group(1).lower()
                    meaning = match.group(2)
                    slang_dict[term] = meaning
        
        return slang_dict
    
    def _extract_food_info(self) -> Dict[str, List[str]]:
        """Extract food and snack information."""
        food_info = {
            'evening_snacks': [],
            'food_areas': [],
            'habits': []
        }
        
        lines = self.knowledge_base.split('\n')
        current_section = None
        
        for line in lines:
            if "### Popular Evening Snacks" in line:
                current_section = 'evening_snacks'
            elif "### Best Food Areas" in line:
                current_section = 'food_areas'
            elif "### Food Habits" in line:
                current_section = 'habits'
            elif line.startswith("## ") and current_section:
                current_section = None
            elif current_section and line.startswith("- **"):
                food_info[current_section].append(line)
        
        return food_info
    
    def _extract_traffic_info(self) -> Dict[str, List[str]]:
        """Extract traffic and transportation information."""
        traffic_info = {
            'peak_hours': [],
            'heavy_routes': [],
            'transport_options': [],
            'tips': []
        }
        
        lines = self.knowledge_base.split('\n')
        current_section = None
        
        for line in lines:
            if "### Peak Hours" in line:
                current_section = 'peak_hours'
            elif "### Heavy Traffic Routes" in line:
                current_section = 'heavy_routes'
            elif "### Local Transport Preferences" in line:
                current_section = 'transport_options'
            elif "### Traffic Tips" in line:
                current_section = 'tips'
            elif line.startswith("## ") and current_section:
                current_section = None
            elif current_section and line.startswith("- **"):
                traffic_info[current_section].append(line)
        
        return traffic_info
    
    def translate_slang(self, term: str) -> str:
        """Translate Chennai slang to meaning."""
        term_lower = term.lower().strip()
        
        if term_lower in self.slang_dict:
            meaning = self.slang_dict[term_lower]
            return f"'{term}' means {meaning} da! 😊"
        
        # Check for partial matches
        for slang_term, meaning in self.slang_dict.items():
            if term_lower in slang_term or slang_term in term_lower:
                return f"'{slang_term}' means {meaning} da! 😊"
        
        return f"Sorry machan, I don't know that slang. Ask me about common Chennai terms! 🤔"
    
    def recommend_food(self, query: str) -> str:
        """Recommend food based on query."""
        query_lower = query.lower()
        
        # Evening snack queries
        if any(word in query_lower for word in ['evening', 'snack', 'sapdalam', 'eat']):
            snacks = ['sundal', 'bajji', 'bonda', 'murukku', 'mixture']
            return f"Machan, evening time la {', '.join(snacks[:3])} semma choice! 😄"
        
        # Area-specific food queries
        if 'marina' in query_lower or 'beach' in query_lower:
            return "Beach la sundal, roasted corn, ice cream best da! 🏖️"
        elif 't nagar' in query_lower or 'pondy bazaar' in query_lower:
            return "Pondy Bazaar la all types of street snacks kedaikum! Bajji bonda try pannu 🍴"
        
        return "Evening snacks ku sundal, bajji, bonda try pannu machan! 😋"
    
    def estimate_traffic(self, query: str) -> str:
        """Estimate traffic conditions."""
        query_lower = query.lower()
        
        # Route-specific traffic
        if 'guindy' in query_lower and 'tambaram' in query_lower:
            return "Peak time na train better option da! GST Road la stuck agiduven 🚂"
        elif 'omr' in query_lower or 'old mahabalipuram' in query_lower:
            return "OMR la office hours heavy traffic irukum. Early start pannu! 🚗"
        elif 'anna salai' in query_lower or 'mount road' in query_lower:
            return "Anna Salai always busy da! Bus or metro try pannu 🚌"
        
        # General traffic advice
        if any(word in query_lower for word in ['traffic', 'jam', 'rush']):
            return "Peak hours avoid pannu machan! 8:30-10:30 AM, 5:30-8:30 PM heavy traffic 🚦"
        
        return "Which route da? GST Road, OMR, Anna Salai - ellam different timings 🛣️"
    
    def chat(self, user_input: str) -> str:
        """Main chat interface."""
        user_input = user_input.strip()
        
        if not user_input:
            return "Enna da, something sollu! 😄"
        
        user_lower = user_input.lower()
        
        # Slang translation queries
        if any(word in user_lower for word in ['meaning', 'means', 'enna', 'what']):
            # Extract potential slang term
            words = user_input.split()
            for word in words:
                clean_word = re.sub(r'[^\w]', '', word)
                if clean_word.lower() in self.slang_dict:
                    return self.translate_slang(clean_word)
        
        # Food queries
        if any(word in user_lower for word in ['food', 'eat', 'snack', 'sapdalam', 'hungry']):
            return self.recommend_food(user_input)
        
        # Traffic queries
        if any(word in user_lower for word in ['traffic', 'route', 'travel', 'transport', 'eppadi']):
            return self.estimate_traffic(user_input)
        
        # Greetings
        if any(word in user_lower for word in ['hi', 'hello', 'vanakkam', 'hey']):
            return "Vanakkam machan! Chennai guide ku ready! Food, traffic, slang - enna venum? 😊"
        
        # Default response
        return "Sorry da, I only know about Chennai food, traffic, and slang. Try asking about evening snacks or traffic routes! 🤷‍♂️"

def main():
    """Interactive chat interface."""
    guide = NammaGuide()
    
    print("🌟 NammaGuide - Chennai Local Guide AI 🌟")
    print("Vanakkam! Ask me about Chennai food, traffic, or slang!")
    print("Type 'exit' to quit\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("Guide: Bye machan! Chennai la safe travel! 👋")
                break
            
            response = guide.chat(user_input)
            print(f"Guide: {response}\n")
            
        except KeyboardInterrupt:
            print("\nGuide: Bye machan! Chennai la safe travel! 👋")
            break
        except Exception as e:
            print(f"Guide: Sorry da, some technical problem! {str(e)} 😅\n")

if __name__ == "__main__":
    main()