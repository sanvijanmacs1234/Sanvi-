export interface Message {
  role: 'user' | 'assistant';
  content: string;
}

export interface GeneratedImage {
  id: string;
  url: string;
  prompt: string;
  quote?: string;
  author?: string;
  timestamp: Date;
}

export interface ChatResponse {
  response: string;
  image_prompt?: string;
  should_generate_image: boolean;
  tokens_used: number;
}
