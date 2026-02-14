let currentLanguage = 'en';

function sendMessage() {
    const userInput = document.getElementById('userInput');
    const message = userInput.value.trim();
    
    if (message === '') return;
    
    // Display user message
    addMessage(message, 'user-message');
    userInput.value = '';
    
    // Show typing indicator
    const typingIndicator = addMessage('Typing...', 'bot-message');
    
    // Send to backend
    fetch('/get_response', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ 
            message: message,
            language: currentLanguage
        })
    })
    .then(response => response.json())
    .then(data => {
        // Remove typing indicator
        typingIndicator.remove();
        
        // Add bot response
        addMessage(data.response, 'bot-message');
        
        // Speak response
        speakResponse(data.response);
    })
    .catch(error => {
        typingIndicator.remove();
        addMessage('Sorry, something went wrong. Please try again.', 'bot-message');
        console.error('Error:', error);
    });
}

function addMessage(text, className) {
    const chatBox = document.getElementById('chatBox');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;
    messageDiv.innerHTML = `<p>${text}</p>`;
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
    return messageDiv;
}

// Enter key to send
document.getElementById('userInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// ==================== VOICE INPUT ====================

function startVoiceInput() {
    if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
        alert('Voice input is not supported in your browser. Please use Google Chrome.');
        return;
    }
    
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const recognition = new SpeechRecognition();
    
    recognition.lang = getLanguageCode(currentLanguage);
    recognition.continuous = false;
    recognition.interimResults = false;
    
    // Show recording indicator
    document.getElementById('recordingIndicator').style.display = 'block';
    document.getElementById('voiceBtn').style.background = 'linear-gradient(135deg, #ff4444 0%, #cc0000 100%)';
    
    recognition.onresult = function(event) {
        const transcript = event.results[0][0].transcript;
        document.getElementById('userInput').value = transcript;
        sendMessage();
    };
    
    recognition.onerror = function(event) {
        console.error('Speech recognition error:', event.error);
        if (event.error === 'no-speech') {
            alert('No speech detected. Please try again.');
        } else {
            alert('Voice recognition error. Please try again.');
        }
        stopRecording();
    };
    
    recognition.onend = function() {
        stopRecording();
    };
    
    recognition.start();
}

function stopRecording() {
    document.getElementById('recordingIndicator').style.display = 'none';
    document.getElementById('voiceBtn').style.background = 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)';
}

// ==================== TEXT-TO-SPEECH ====================

function speakResponse(text) {
    if ('speechSynthesis' in window) {
        // Cancel any ongoing speech
        window.speechSynthesis.cancel();
        
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = getLanguageCode(currentLanguage);
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        utterance.volume = 1.0;
        
        window.speechSynthesis.speak(utterance);
    }
}

// ==================== MULTI-LANGUAGE ====================

const translations = {
    en: {
        placeholder: "Type your question here...",
        greeting: "Hello! How can I help you today? You can type or use voice input! 😊"
    },
    hi: {
        placeholder: "अपना सवाल यहाँ टाइप करें...",
        greeting: "नमस्ते! मैं आपकी कैसे मदद कर सकता हूं? आप टाइप कर सकते हैं या वॉइस का उपयोग कर सकते हैं! 😊"
    },
    es: {
        placeholder: "Escribe tu pregunta aquí...",
        greeting: "¡Hola! ¿Cómo puedo ayudarte hoy? ¡Puedes escribir o usar entrada de voz! 😊"
    },
    fr: {
        placeholder: "Tapez votre question ici...",
        greeting: "Bonjour! Comment puis-je vous aider aujourd'hui? Vous pouvez taper ou utiliser la saisie vocale! 😊"
    }
};

function changeLanguage() {
    currentLanguage = document.getElementById('languageSelect').value;
    document.getElementById('userInput').placeholder = translations[currentLanguage].placeholder;
    
    // Update greeting
    const chatBox = document.getElementById('chatBox');
    chatBox.innerHTML = `
        <div class="message bot-message">
            <p>${translations[currentLanguage].greeting}</p>
        </div>
    `;
}

function getLanguageCode(lang) {
    const langCodes = {
        'en': 'en-US',
        'hi': 'hi-IN',
        'es': 'es-ES',
        'fr': 'fr-FR'
    };
    return langCodes[lang] || 'en-US';
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    console.log('Chatbot initialized successfully!');
});