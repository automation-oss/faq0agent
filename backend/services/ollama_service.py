"""
Ollama service using LangChain for AI response generation.
"""
from typing import List, Dict, Optional
from langchain_community.llms import Ollama
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from langchain.memory import ConversationBufferMemory
from langchain.chains import LLMChain

from config import config
from utils.logger import logger
from services.prompt_templates import get_prompt_template, format_context
from services.coding_knowledge import get_coding_knowledge, format_coding_knowledge


class OllamaService:
    """Service for generating AI responses using Ollama via LangChain"""
    
    def __init__(self):
        """Initialize Ollama LLM"""
        self.llm = None
        try:
            self.llm = Ollama(
                base_url=config.OLLAMA_BASE_URL,
                model=config.OLLAMA_MODEL,
                temperature=0.7,  # Balanced creativity
            )
            logger.info(f"Ollama initialized with model: {config.OLLAMA_MODEL}")
        except Exception as e:
            logger.error(f"Failed to initialize Ollama: {str(e)}")
            logger.error(f"Will retry on first request")
    
    def generate_response(
        self,
        user_message: str,
        category: str = "General Healthcare Knowledge",
        history: List[Dict] = None,
        search_context: Dict = None,
        source_type: str = "none"
    ) -> str:
        """
        Generate AI response using Ollama.
        
        Args:
            user_message: User's input message
            category: Conversation category
            history: Conversation history
            search_context: Context from web scraping
            source_type: Type of source ('billingparadise', 'external', or 'none')
            
        Returns:
            Generated response text
        """
        try:
            # Lazy initialization - retry if initial connection failed
            if self.llm is None:
                logger.info("Retrying Ollama initialization...")
                self.llm = Ollama(
                    base_url=config.OLLAMA_BASE_URL,
                    model=config.OLLAMA_MODEL,
                    temperature=0.7,
                )
                logger.info(f"Ollama initialized with model: {config.OLLAMA_MODEL}")
            
            # Prepare context from search results
            has_context = bool(search_context and search_context.get('content'))
            context_text = ""
            
            # Check if this is a medical coding question
            coding_keywords = ['modifier', 'cpt', 'icd', 'code', 'coding', 'hcpcs', 'bundling', 'unbundle']
            is_coding_question = any(keyword in user_message.lower() for keyword in coding_keywords)
            
            # Try to get coding knowledge for specific questions
            coding_knowledge = None
            if is_coding_question and not has_context:
                # Extract what they're asking about (e.g., "modifier 25")
                words = user_message.lower().split()
                for i, word in enumerate(words):
                    for keyword in coding_keywords:
                        if keyword in word:
                            # Get context from next words
                            search_term = ' '.join(words[i:min(i+3, len(words))])
                            coding_knowledge = get_coding_knowledge(search_term)
                            if coding_knowledge:
                                logger.info(f"Found coding knowledge for: {search_term}")
                                break
                    if coding_knowledge:
                        break
            
            if has_context:
                context_text = format_context(
                    search_context.get('content', ''),
                    search_context.get('primaryUrl'),
                    source=source_type
                )
                logger.info(f"Using context from source: {source_type}")
            elif coding_knowledge:
                # Use coding knowledge as context for medical coding questions
                context_text = format_coding_knowledge(coding_knowledge)
                logger.info(f"Using medical coding knowledge base")
                has_context = True
                source_type = "coding_knowledge"
            
            # Get appropriate prompt template based on context source
            prompt = get_prompt_template(has_context=has_context, context_source=source_type if source_type != "none" else "billingparadise")
            
            # Convert history to LangChain message format
            chat_history = self._format_history(history or [])
            
            # Prepare input variables
            input_vars = {
                "input": user_message,
                "chat_history": chat_history
            }
            
            if has_context:
                input_vars["context"] = context_text
            
            # Create chain
            chain = LLMChain(llm=self.llm, prompt=prompt)
            
            # Generate response
            logger.info(f"Generating response for category: {category}")
            response = chain.invoke(input_vars)
            
            # Extract text from response
            response_text = response.get('text', '').strip()
            
            # Ensure response is concise
            if len(response_text) > config.MAX_RESPONSE_LENGTH:
                # Try to cut at sentence boundary
                sentences = response_text.split('. ')
                truncated = ''
                for sentence in sentences:
                    if len(truncated) + len(sentence) + 2 <= config.MAX_RESPONSE_LENGTH:
                        truncated += sentence + '. '
                    else:
                        break
                response_text = truncated.strip() if truncated else response_text[:config.MAX_RESPONSE_LENGTH]
            
            logger.info(f"Response generated: {len(response_text)} characters")
            return response_text
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            # Return fallback response
            return self._get_fallback_response(category)
    
    def _format_history(self, history: List[Dict]) -> List:
        """
        Format conversation history for LangChain.
        
        Args:
            history: List of message dictionaries
            
        Returns:
            List of LangChain message objects
        """
        messages = []
        
        # Only include recent history to avoid context overflow
        recent_history = history[-6:] if len(history) > 6 else history
        
        for msg in recent_history:
            role = msg.get('role', 'user')
            content = msg.get('content', '')
            
            if role == 'user':
                messages.append(HumanMessage(content=content))
            elif role == 'assistant':
                messages.append(AIMessage(content=content))
        
        return messages
    
    def _get_fallback_response(self, category: str) -> str:
        """
        Get fallback response when AI generation fails.
        
        Args:
            category: Conversation category
            
        Returns:
            Fallback response text with marketing angle
        """
        fallback_responses = {
            'Medical Coding': "Great question! Medical coding requires expertise in ICD-10-CM, CPT, and HCPCS guidelines. BillingParadise.com has certified coding specialists who ensure 99.5% accuracy and compliance. Would you like a free coding audit?",
            'Healthcare RCM': "RCM optimizes your entire billing cycle from patient registration to final payment. BillingParadise.com has helped 500+ practices increase revenue by 20-30%. Let's discuss how we can boost your revenue cycle.",
            'Claims & Denials': "Claim denials cost practices thousands annually. BillingParadise.com's denial management experts reduce denials by 40% through proactive monitoring and expert appeals. Schedule a free denial analysis?",
            'Career Guidance': "Healthcare careers are rewarding and in-demand! BillingParadise.com offers certification training and professional development programs. Want to explore your career options with us?",
        }
        
        return fallback_responses.get(
            category,
            "I'm here to help with medical billing, RCM, coding, and healthcare operations! BillingParadise.com specializes in comprehensive solutions that boost practice revenue. What specific challenge can I help you solve?"
        )
    
    def test_connection(self) -> bool:
        """
        Test connection to Ollama.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            if self.llm is None:
                self.llm = Ollama(
                    base_url=config.OLLAMA_BASE_URL,
                    model=config.OLLAMA_MODEL,
                    temperature=0.7,
                )
            response = self.llm.invoke("Hello")
            logger.info("Ollama connection test successful")
            return True
        except Exception as e:
            logger.error(f"Ollama connection test failed: {str(e)}")
            return False


# Global Ollama service instance
ollama_service = OllamaService()
