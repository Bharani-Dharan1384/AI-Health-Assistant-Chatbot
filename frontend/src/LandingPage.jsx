import React from 'react';
import './LandingPage.css';

function LandingPage({ onStartChat }) {
  return (
    <div className="landing-page">
      {/* Animated background gradient */}
      <div className="landing-background"></div>
      
      {/* Floating AI particles */}
      <div className="particles-container">
        <div className="particle particle-1"></div>
        <div className="particle particle-2"></div>
        <div className="particle particle-3"></div>
        <div className="particle particle-4"></div>
        <div className="particle particle-5"></div>
        <div className="particle particle-6"></div>
      </div>

      {/* Animated medical icons */}
      <div className="medical-icons">
        <svg className="icon-heartbeat" viewBox="0 0 100 50" xmlns="http://www.w3.org/2000/svg">
          <path d="M10 25 L20 15 L30 25 L40 10 L50 25 L60 20 L70 25 L80 15 L90 25" 
                stroke="#ffffff" 
                strokeWidth="2" 
                fill="none" 
                strokeLinecap="round"/>
        </svg>
        <svg className="icon-dna" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
          <path d="M50 10 Q30 30 50 50 T50 90" 
                stroke="#ffffff" 
                strokeWidth="2" 
                fill="none" 
                strokeLinecap="round"/>
          <path d="M50 10 Q70 30 50 50 T50 90" 
                stroke="#ffffff" 
                strokeWidth="2" 
                fill="none" 
                strokeLinecap="round"/>
        </svg>
        <svg className="icon-cross" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
          <line x1="50" y1="20" x2="50" y2="80" stroke="#ffffff" strokeWidth="3" strokeLinecap="round"/>
          <line x1="20" y1="50" x2="80" y2="50" stroke="#ffffff" strokeWidth="3" strokeLinecap="round"/>
        </svg>
      </div>

      {/* Main content */}
      <div className="landing-content">
        {/* AI Robot/Assistant Illustration */}
        <div className="ai-illustration">
          <div className="robot-face">
            <div className="robot-eye left-eye"></div>
            <div className="robot-eye right-eye"></div>
            <div className="robot-mouth"></div>
          </div>
          <div className="pulse-ring pulse-ring-1"></div>
          <div className="pulse-ring pulse-ring-2"></div>
          <div className="pulse-ring pulse-ring-3"></div>
        </div>

        {/* Headline */}
        <h1 className="landing-headline">
          Your Personal AI Health Assistant
        </h1>

        {/* Subtitle */}
        <p className="landing-subtitle">
          Smart. Safe. Always available.
        </p>

        {/* CTA Button */}
        <button 
          className="cta-button"
          onClick={onStartChat}
        >
          <span className="cta-text">Let's Chat with AI</span>
          <span className="cta-arrow">→</span>
        </button>
      </div>

      {/* Safety disclaimer at bottom */}
      <div className="landing-disclaimer">
        <span className="disclaimer-icon">⚠️</span>
        <span>This is not a medical diagnosis. Please consult a doctor.</span>
      </div>
    </div>
  );
}

export default LandingPage;