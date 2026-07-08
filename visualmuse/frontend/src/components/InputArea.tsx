import React, { useState } from 'react';
import { FiSend } from 'react-icons/fi';

interface InputAreaProps {
  onSendMessage: (message: string) => void;
  isLoading: boolean;
}

export const InputArea: React.FC<InputAreaProps> = ({ onSendMessage, isLoading }) => {
  const [input, setInput] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (input.trim() && !isLoading) {
      onSendMessage(input);
      setInput('');
    }
  };

  return (
    <form className="input-area" onSubmit={handleSubmit}>
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Tell me what to create... (e.g., 'Generate a beautiful forest with magical lights')"
        disabled={isLoading}
        className="input-field"
      />
      <button
        type="submit"
        disabled={isLoading || !input.trim()}
        className="send-button"
      >
        <FiSend /> {isLoading ? 'Creating...' : 'Send'}
      </button>
    </form>
  );
};
