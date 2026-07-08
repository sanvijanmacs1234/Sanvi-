import React from 'react';
import { ChatMessage } from './ChatMessage';
import { motion } from 'framer-motion';
import { Message } from '../types';

interface ChatContainerProps {
  messages: Message[];
  isLoading: boolean;
  messagesEndRef: React.RefObject<HTMLDivElement>;
}

export const ChatContainer: React.FC<ChatContainerProps> = ({
  messages,
  isLoading,
  messagesEndRef,
}) => {
  return (
    <div className="chat-container">
      {messages.length === 0 ? (
        <div className="welcome-message">
          <div className="welcome-content">
            <h2>👋 Welcome to VisualMuse!</h2>
            <p>Start a conversation and ask me to create beautiful images with inspiring quotes.</p>
            <div className="suggestions">
              <h3>Try asking:</h3>
              <ul>
                <li>"Create a stunning sunset over mountains"</li>
                <li>"Design a futuristic cyberpunk city"</li>
                <li>"Generate a peaceful meditation space"</li>
                <li>"Visualize abstract art about creativity"</li>
              </ul>
            </div>
          </div>
        </div>
      ) : (
        <div className="messages-list">
          {messages.map((msg, idx) => (
            <motion.div
              key={idx}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3 }}
            >
              <ChatMessage message={msg} />
            </motion.div>
          ))}
          {isLoading && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="loading-indicator"
            >
              <div className="typing-dots">
                <span></span>
                <span></span>
                <span></span>
              </div>
              <p>VisualMuse is thinking...</p>
            </motion.div>
          )}
          <div ref={messagesEndRef} />
        </div>
      )}
    </div>
  );
};
