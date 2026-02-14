import json
import random
import re
from googletrans import Translator

translator = Translator()

# Load FAQ data
with open('data/faqs.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# Define keywords for each intent
INTENT_KEYWORDS = {
    "greeting": ["hi", "hello", "hey", "namaste", "good morning", "good evening"],
    "admission": ["admission", "apply", "application", "how to join", "enroll", "registration"],
    "courses": ["course", "courses", "program", "programs", "branch", "branches", 
                "degree", "stream", "offer", "available", "study", "departments"],
    
    "fees": ["fee", "fees", "cost", "tuition", "payment", "price", "charge", 
             "money", "expensive", "cheap", "afford"],
    
    "placement": ["placement", "placements", "job", "jobs", "package", "salary", 
                  "companies", "recruiter", "career", "hire", "employ"],
    
    "eligibility": ["eligibility", "eligible", "qualify", "qualification", "criteria", "marks", "percentage"],
    "hostel": ["hostel", "accommodation", "room", "rooms", "residence", "stay"],
    "scholarship": ["scholarship", "scholarships", "financial aid", "waiver", "discount"],
    "contact": ["contact", "phone", "email", "address", "reach", "location"],
    "exam": ["exam", "entrance", "test", "jee", "cat", "mat"],
    "library": ["library", "books", "study", "reading"],
    "sports": ["sports", "games", "cricket", "football", "gym"],
    "goodbye": ["bye", "goodbye", "thank", "thanks"]
}

def preprocess(text):
    """Clean and normalize text"""
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    text = ' '.join(text.split())
    return text

def detect_intent(user_input):
    """Detect intent based on keywords"""
    user_input_clean = preprocess(user_input)
    user_words = user_input_clean.split()
    
    print(f"User words: {user_words}")  # Debug
    
    intent_scores = {}
    
    # Score each intent based on keyword matches
    for intent_tag, keywords in INTENT_KEYWORDS.items():
        score = 0
        matched_keywords = []
        
        for keyword in keywords:
            keyword_words = keyword.split()
            
            # Check if all words in keyword are in user input
            if all(word in user_input_clean for word in keyword_words):
                score += len(keyword_words)  # Multi-word keywords get higher score
                matched_keywords.append(keyword)
        
        if score > 0:
            intent_scores[intent_tag] = score
            print(f"Intent '{intent_tag}' | Score: {score} | Matched: {matched_keywords}")  # Debug
    
    # Return intent with highest score
    if intent_scores:
        best_intent = max(intent_scores, key=intent_scores.get)
        print(f"Best intent: {best_intent}")  # Debug
        return best_intent
    
    return None

def get_response(user_input, language='en'):
    """Get response based on detected intent"""
    
    original_input = user_input
    
    # If not English, translate to English first
    if language != 'en':
        try:
            translated = translator.translate(user_input, src=language, dest='en')
            user_input = translated.text
            print(f"Translated '{original_input}' to '{user_input}'")
        except Exception as e:
            print(f"Translation error: {e}")
    
    # Detect intent
    detected_intent = detect_intent(user_input)
    
    # Find matching intent in data
    response = None
    if detected_intent:
        for intent in data['intents']:
            if intent['tag'] == detected_intent:
                response = random.choice(intent['responses'])
                break
    
    # Fallback response
    if not response:
        response = """I'm sorry, I didn't understand that. You can ask me about:

📚 Courses - "What courses do you offer?"
💰 Fees - "What is the fee structure?"
📝 Admissions - "How to apply?"
🏆 Placements - "What is the placement record?"
🏠 Hostel - "Do you have hostel facilities?"
🎓 Scholarships - "Are scholarships available?"
📞 Contact - "How to contact you?"
✅ Eligibility - "What are the eligibility criteria?"
📖 Library - "Tell me about library"
⚽ Sports - "What sports facilities available?"
"""
    
    # Translate response back to user's language
    if language != 'en':
        try:
            translated_response = translator.translate(response, src='en', dest=language)
            response = translated_response.text
        except Exception as e:
            print(f"Translation error: {e}")
    
    return response

# Test function
if __name__ == "__main__":
    print("=" * 60)
    print("COLLEGE ADMISSION CHATBOT - TEST MODE")
    print("=" * 60)
    print("\nTry these questions:")
    print("1. What courses do you offer?")
    print("2. What is the fee structure?")
    print("3. Tell me about placements")
    print("4. How to apply?")
    print("5. Hostel facilities?")
    print("\nType 'quit' to exit\n")
    print("=" * 60)
    
    while True:
        user_input = input("\n🧑 You: ")
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("🤖 Chatbot: Goodbye!")
            break
        
        print("\n" + "-" * 60)
        response = get_response(user_input)
        print("-" * 60)
        print(f"\n🤖 Chatbot: {response}\n")