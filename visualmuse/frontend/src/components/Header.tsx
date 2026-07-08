import React from 'react';
import { FiStar } from 'react-icons/fi';

export const Header: React.FC = () => {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <FiStar className="logo-icon" />
          <h1>✨ VisualMuse</h1>
        </div>
        <p className="tagline">Your AI Creative Companion - Chat, Imagine, Create</p>
      </div>
    </header>
  );
};
