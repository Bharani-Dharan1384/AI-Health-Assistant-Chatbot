import React, { useState, useRef, useEffect } from 'react';
import './ChatPage.css';

function ChatPage() {
  // State for chat history
  const [chatHistory, setChatHistory] = useState([]);
  // State for user input
  const [input, setInput] = useState('');
  // State for typing indicator
  const [isTyping, setIsTyping] = useState(false);
  // Refs for auto-scrolling
  const chatEndRef = useRef(null);
  const chatHistoryRef = useRef(null);

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    scrollToBottom();
  }, [chatHistory, isTyping]);

  const scrollToBottom = () => {
    if (chatHistoryRef.current) {
      chatHistoryRef.current.scrollTop = chatHistoryRef.current.scrollHeight;
    }
  };

  // Function to format timestamp
  const formatTimestamp = (date) => {
    return date.toLocaleTimeString('en-US', { 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  };

  // Default fallback response if backend fails
  const getDefaultBotResponse = (userMessage) => {
    const lowerMsg = userMessage.toLowerCase();
    
    if (lowerMsg.includes('fever') || lowerMsg.includes('temperature')) {
      return "Fever often indicates an infection. Rest, stay hydrated, and monitor your temperature. If it persists or is very high, see a doctor. This is not a medical diagnosis. Please consult a doctor.";
    } else if (lowerMsg.includes('headache') || lowerMsg.includes('head pain')) {
      return "Headaches can have various causes. Rest, stay hydrated, and avoid triggers. If severe or persistent, consult a doctor. This is not a medical diagnosis. Please consult a doctor.";
    } else if (lowerMsg.includes('tired') || lowerMsg.includes('fatigue')) {
      return "Fatigue can have many causes. Ensure adequate rest, hydration, and nutrition. If persistent, consider consulting a healthcare provider. This is not a medical diagnosis. Please consult a doctor.";
    } else {
      return "I understand your concern. Based on general health guidelines, maintaining rest, hydration, and monitoring symptoms is important. If symptoms persist or worsen, please consult a healthcare professional. This is not a medical diagnosis. Please consult a doctor.";
    }
  };

  // Function to handle sending message
  const handleSend = async () => {
    if (!input.trim()) return;

    const userMessageText = input.trim();
    const timestamp = new Date();

    // Add user message to history
    const userMessage = { 
      type: 'user', 
      message: userMessageText,
      timestamp: timestamp
    };
    setChatHistory(prev => [...prev, userMessage]);

    // Clear input
    setInput('');

    // Show typing indicator
    setIsTyping(true);

    try {
      // POST to backend
      const response = await fetch('http://localhost:5000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: userMessageText }),
      });

      // Hide typing indicator
      setIsTyping(false);

      let aiReply = '';

      if (response.ok) {
        try {
          const data = await response.json();
          
          // Handle new response format: {reply: "string"}
          if (data && data.reply) {
            aiReply = data.reply;
          } else if (data && data.response) {
            // Legacy format support
            if (typeof data.response === 'string') {
              aiReply = data.response;
            } else if (data.response.advice) {
              aiReply = data.response.advice;
              if (data.disclaimer) {
                aiReply += ' ' + data.disclaimer;
              }
            } else {
              aiReply = JSON.stringify(data.response);
            }
          } else {
            aiReply = getDefaultBotResponse(userMessageText);
          }
        } catch (parseError) {
          console.error('Error parsing response:', parseError);
          aiReply = getDefaultBotResponse(userMessageText);
        }
      } else {
        console.error('HTTP error:', response.status);
        aiReply = getDefaultBotResponse(userMessageText);
      }

      // Ensure we have a reply
      if (!aiReply || aiReply.trim().length === 0) {
        aiReply = getDefaultBotResponse(userMessageText);
      }

      // Add AI response to history
      const aiMessage = { 
        type: 'ai', 
        message: aiReply,
        timestamp: new Date()
      };
      setChatHistory(prev => [...prev, aiMessage]);

    } catch (error) {
      setIsTyping(false);
      console.error('Fetch error:', error);
      
      // Always show a bot reply, never show error to user
      const aiMessage = { 
        type: 'ai', 
        message: getDefaultBotResponse(userMessageText),
        timestamp: new Date()
      };
      setChatHistory(prev => [...prev, aiMessage]);
    }
  };

  return (
    <div className="chat-page">
      {/* Animated background */}
      <div className="chat-background"></div>

      {/* Glassmorphism chat card */}
      <div className="chat-card">
        {/* Header */}
        <div className="chat-header">
          <div className="header-left">
            <div className="bot-avatar">
              <span className="bot-icon">🤖</span>
            </div>
            <div className="header-text">
              <h2>AI Health Assistant</h2>
              <div className="status-indicator">
                <span className="status-dot"></span>
                <span className="status-text">Online • Analyzing symptoms</span>
              </div>
            </div>
          </div>
        </div>

        {/* Chat messages area */}
        <div className="chat-messages" ref={chatHistoryRef}>
          {chatHistory.length === 0 && (
            <div className="welcome-message">
              <div className="welcome-icon">👋</div>
              <h3>Welcome! I'm your AI Health Assistant</h3>
              <p>Describe your symptoms and I'll provide general health advice.</p>
              <p className="example-text">Try: "I have fever from morning"</p>
            </div>
          )}

          {chatHistory.map((msg, index) => (
            <div key={index} className={`message-wrapper ${msg.type}`}>
              {msg.type === 'ai' && (
                <div className="bot-avatar-small">
                  <span className="bot-icon-small">🤖</span>
                </div>
              )}
              <div className={`message-bubble ${msg.type}`}>
                <div className="message-text">{msg.message}</div>
                <div className="message-timestamp">{formatTimestamp(msg.timestamp)}</div>
              </div>
            </div>
          ))}

          {/* Typing indicator */}
          {isTyping && (
            <div className="message-wrapper ai">
              <div className="bot-avatar-small">
                <span className="bot-icon-small">🤖</span>
              </div>
              <div className="message-bubble ai typing-indicator">
                <div className="typing-text">AI is analyzing your symptoms...</div>
                <div className="typing-dots">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          )}

          <div ref={chatEndRef}></div>
        </div>

        {/* Input area */}
        <div className="chat-input-area">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Describe your symptoms..."
            onKeyPress={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                handleSend();
              }
            }}
            disabled={isTyping}
            className="chat-input"
          />
          <button 
            onClick={handleSend} 
            disabled={isTyping || !input.trim()}
            className="send-button"
          >
            <svg className="send-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M22 2L11 13" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
              <path d="M22 2L15 22L11 13L2 9L22 2Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            </svg>
          </button>
        </div>
      </div>

      {/* Sticky safety disclaimer */}
      <div className="sticky-disclaimer">
        <span className="disclaimer-icon">⚠️</span>
        <span>This is not a medical diagnosis. Please consult a doctor.</span>
      </div>
    </div>
  );
}

export default ChatPage;