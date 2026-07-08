import React, { useState, useRef, useEffect } from 'react';
import './App.scss';
import { ChatContainer } from './components/ChatContainer';
import { InputArea } from './components/InputArea';
import { ImageGallery } from './components/ImageGallery';
import { Header } from './components/Header';
import axios from 'axios';

interface Message {
  role: 'user' | 'assistant';
  content: string;
}

interface GeneratedImage {
  id: string;
  url: string;
  prompt: string;
  quote?: string;
  author?: string;
  timestamp: Date;
}

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const App: React.FC = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [generatedImages, setGeneratedImages] = useState<GeneratedImage[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (userMessage: string) => {
    if (!userMessage.trim()) return;

    setError(null);
    const newMessages = [...messages, { role: 'user' as const, content: userMessage }];
    setMessages(newMessages);
    setIsLoading(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/chat`, {
        message: userMessage,
        conversation_history: messages,
      });

      const { response: aiResponse, image_prompt, should_generate_image } = response.data;

      setMessages((prev) => [...prev, { role: 'assistant', content: aiResponse }]);

      if (should_generate_image && image_prompt) {
        generateImage(image_prompt, userMessage);
      }
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || 'Failed to get response';
      setError(errorMessage);
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', content: `Sorry, I encountered an error: ${errorMessage}` },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const generateImage = async (imagePrompt: string, userPrompt: string) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/random-image-with-quote`, {
        prompt: imagePrompt,
        style: 'digital art',
      });

      const { image_id, image_url, quote, author } = response.data;

      const newImage: GeneratedImage = {
        id: image_id,
        url: `${API_BASE_URL}${image_url}`,
        prompt: userPrompt,
        quote,
        author,
        timestamp: new Date(),
      };

      setGeneratedImages((prev) => [newImage, ...prev]);
    } catch (err: any) {
      console.error('Image generation failed:', err);
      setError('Failed to generate image');
    }
  };

  return (
    <div className="app">
      <Header />
      <div className="app-container">
        <div className="chat-section">
          <ChatContainer messages={messages} isLoading={isLoading} messagesEndRef={messagesEndRef} />
          <InputArea onSendMessage={handleSendMessage} isLoading={isLoading} />
        </div>
        <div className="gallery-section">
          <ImageGallery images={generatedImages} />
        </div>
      </div>
      {error && (
        <div className="error-banner">
          <p>{error}</p>
          <button onClick={() => setError(null)}>Dismiss</button>
        </div>
      )}
    </div>
  );
};

export default App;
