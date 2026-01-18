import React, { useState } from 'react';
import LandingPage from './LandingPage';
import ChatPage from './ChatPage';
import './App.css';

function App() {
  // State to control which page to show
  const [showChat, setShowChat] = useState(false);

  // Handle transition from landing to chat
  const handleStartChat = () => {
    setShowChat(true);
  };

  return (
    <div className="App">
      {/* Smooth transition wrapper */}
      <div className={`page-transition ${showChat ? 'chat-active' : 'landing-active'}`}>
        {/* Landing Page */}
        <div className={`page-container landing-container ${showChat ? 'fade-out' : 'fade-in'}`}>
          {!showChat && <LandingPage onStartChat={handleStartChat} />}
        </div>

        {/* Chat Page */}
        <div className={`page-container chat-container ${showChat ? 'fade-in' : 'fade-out'}`}>
          {showChat && <ChatPage />}
        </div>
      </div>
    </div>
  );
}

export default App;