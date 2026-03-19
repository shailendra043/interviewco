"""
AI Response Engine - LLM Integration
Supports OpenAI, Google Gemini, Claude, and local Ollama models
"""

import time
from typing import Optional, Dict, List
from loguru import logger
from src.config.settings import AppSettings, AIProvider, ResponseTone


class ResponseEngine:
    """Generate AI responses for interview questions"""

    def __init__(self, provider: Optional[AIProvider] = None):
        """
        Initialize response engine
        
        Args:
            provider: AI provider to use (default from settings)
        """
        self.provider = provider or AppSettings.DEFAULT_AI_PROVIDER
        self.language = AppSettings.DEFAULT_LANGUAGE.value
        self.tone = AppSettings.DEFAULT_RESPONSE_TONE
        self.timeout = AppSettings.RESPONSE_TIMEOUT
        
        self._init_provider()
        logger.info(f"ResponseEngine initialized with provider: {self.provider}")

    def _init_provider(self):
        """Initialize the selected provider"""
        if self.provider == AIProvider.OPENAI:
            import openai
            openai.api_key = AppSettings.OPENAI_API_KEY
        elif self.provider == AIProvider.GOOGLE:
            import google.generativeai as genai
            genai.configure(api_key=AppSettings.GOOGLE_API_KEY)
        elif self.provider == AIProvider.ANTHROPIC:
            from anthropic import Anthropic
            self.client = Anthropic(api_key=AppSettings.ANTHROPIC_API_KEY)

    def generate_response(self, question: str, context: Optional[Dict] = None) -> str:
        """
        Generate response to interview question
        
        Args:
            question: Interview question
            context: Additional context (resume, language, tone, etc.)
            
        Returns:
            AI-generated response
        """
        if not question or not question.strip():
            logger.warning("Empty question provided")
            return ""
        
        # Merge context
        if context:
            self.language = context.get("language", self.language)
            self.tone = context.get("tone", self.tone)
        
        # Build prompt
        prompt = self._build_prompt(question, context)
        
        try:
            if self.provider == AIProvider.OPENAI:
                return self._generate_openai(prompt)
            elif self.provider == AIProvider.GOOGLE:
                return self._generate_google(prompt)
            elif self.provider == AIProvider.ANTHROPIC:
                return self._generate_anthropic(prompt)
            elif self.provider == AIProvider.OLLAMA:
                return self._generate_ollama(prompt)
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return f"Error: Could not generate response. {str(e)}"

    def _build_prompt(self, question: str, context: Optional[Dict] = None) -> str:
        """Build system and user prompt"""
        # System prompt based on tone
        tone_prompts = {
            ResponseTone.FORMAL: "You are a professional consultant helping in a job interview. Provide formal, well-structured responses.",
            ResponseTone.CASUAL: "You are a friendly colleague helping in a job interview. Keep responses conversational but knowledgeable.",
            ResponseTone.TECHNICAL: "You are a technical expert helping in a coding interview. Provide detailed technical explanations with code examples.",
            ResponseTone.BEGINNER_FRIENDLY: "You are a mentor helping someone new to the field. Explain concepts simply without jargon.",
        }
        
        system_prompt = tone_prompts.get(self.tone, tone_prompts[ResponseTone.TECHNICAL])
        
        # Add context if available
        if context:
            if context.get("resume"):
                system_prompt += f"\n\nCandidate's background: {context['resume']}"
            if context.get("role"):
                system_prompt += f"\nApplying for: {context['role']}"
            if context.get("company"):
                system_prompt += f"\nCompany: {context['company']}"
        
        # Language instruction
        system_prompt += f"\n\nRespond in {self.language}."
        
        # Length constraint
        system_prompt += f"\n\nKeep responses concise ({AppSettings.MAX_RESPONSE_LENGTH} characters max)."
        
        return system_prompt

    def _generate_openai(self, prompt: str) -> str:
        """Generate using OpenAI GPT-4"""
        try:
            import openai
            
            response = openai.ChatCompletion.create(
                model=AppSettings.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=300,
                timeout=self.timeout
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"OpenAI error: {e}")
            raise

    def _generate_google(self, prompt: str) -> str:
        """Generate using Google Gemini"""
        try:
            import google.generativeai as genai
            
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=300,
                    timeout=self.timeout
                )
            )
            
            return response.text.strip()
        except Exception as e:
            logger.error(f"Google error: {e}")
            raise

    def _generate_anthropic(self, prompt: str) -> str:
        """Generate using Anthropic Claude"""
        try:
            message = self.client.messages.create(
                model=AppSettings.ANTHROPIC_MODEL,
                max_tokens=300,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                timeout=self.timeout
            )
            
            return message.content[0].text.strip()
        except Exception as e:
            logger.error(f"Anthropic error: {e}")
            raise

    def _generate_ollama(self, prompt: str) -> str:
        """Generate using local Ollama model"""
        try:
            import requests
            
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "neural-chat",
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.7,
                },
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                return response.json()["response"].strip()
            else:
                raise Exception(f"Ollama error: {response.status_code}")
        except Exception as e:
            logger.error(f"Ollama error: {e}")
            raise

    def set_language(self, language: str):
        """Set response language"""
        self.language = language

    def set_tone(self, tone: ResponseTone):
        """Set response tone"""
        self.tone = tone

    def switch_provider(self, provider: AIProvider):
        """Switch to different provider"""
        self.provider = provider
        self._init_provider()
        logger.info(f"Switched to provider: {provider}")


class ConversationManager:
    """Manage conversation context and history"""

    def __init__(self, max_history: int = 10):
        """
        Initialize conversation manager
        
        Args:
            max_history: Maximum conversation history to keep
        """
        self.history: List[Dict] = []
        self.max_history = max_history
        self.context = {}

    def add_message(self, role: str, content: str):
        """Add message to history"""
        self.history.append({"role": role, "content": content})
        
        # Keep only recent messages
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]

    def get_context_prompt(self) -> str:
        """Build context from history"""
        if not self.history:
            return ""
        
        context = "Previous conversation:\n"
        for msg in self.history[-5:]:  # Last 5 messages
            context += f"{msg['role'].upper()}: {msg['content']}\n"
        
        return context

    def clear_history(self):
        """Clear conversation history"""
        self.history = []

    def set_context(self, context: Dict):
        """Set additional context"""
        self.context = context

    def get_history(self) -> List[Dict]:
        """Get full conversation history"""
        return self.history.copy()
