from google import genai
from config import Config
import os

class AIService:
    """Service for AI-powered research assistance using Google Gemini"""
    
    def __init__(self):
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize the Gemini client"""
        try:
            api_key = Config.GOOGLE_API_KEY
            if api_key:
                os.environ['GOOGLE_API_KEY'] = api_key
                self.client = genai.Client()
            else:
                print("Warning: GOOGLE_API_KEY not set. AI features will be disabled.")
        except Exception as e:
            print(f"Error initializing AI client: {e}")
            self.client = None
    
    def is_available(self):
        """Check if AI service is available"""
        return self.client is not None
    
    def summarize_research(self, research_data):
        """Generate a summary for research entry"""
        if not self.is_available():
            return {"error": "AI service is not available. Please configure GOOGLE_API_KEY."}
        
        try:
            # Build prompt from research data
            prompt = f"""As a legislative research assistant, create a concise summary of the following research entry.
Focus on the key points, objectives, and expected impact.

Title: {research_data.get('title', 'N/A')}

Problem Statement:
{research_data.get('problem_statement', 'N/A')}

Objectives:
{research_data.get('objectives', 'N/A')}

Impact Assessment:
{research_data.get('impact_assessment', 'N/A')}

Provide a professional 2-3 paragraph summary that can be used in official legislative documents."""

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            
            return {
                "success": True,
                "summary": response.text
            }
            
        except Exception as e:
            return {
                "error": f"Failed to generate summary: {str(e)}"
            }
    
    def suggest_legal_basis(self, topic, problem_statement):
        """Suggest possible legal bases for a research topic"""
        if not self.is_available():
            return {"error": "AI service is not available. Please configure GOOGLE_API_KEY."}
        
        try:
            prompt = f"""As a Philippine legislative research assistant, suggest possible legal bases for the following topic.
Include relevant provisions from the Philippine Constitution, Republic Acts (RAs), Executive Orders (EOs), 
Local Government Code provisions, or previous ordinances that might be relevant.

Topic: {topic}

Problem Statement:
{problem_statement}

Provide:
1. Relevant constitutional provisions
2. National laws (RAs) that may apply
3. Local Government Code provisions
4. Suggested research directions

Format your response in a clear, structured way suitable for legislative staff."""

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            
            return {
                "success": True,
                "suggestions": response.text
            }
            
        except Exception as e:
            return {
                "error": f"Failed to generate legal basis suggestions: {str(e)}"
            }
    
    def draft_problem_statement(self, topic, context):
        """Help draft a problem statement"""
        if not self.is_available():
            return {"error": "AI service is not available. Please configure GOOGLE_API_KEY."}
        
        try:
            prompt = f"""As a legislative research assistant, help draft a clear problem statement for the following topic.

Topic: {topic}

Context:
{context}

Create a well-structured problem statement that:
1. Clearly defines the issue
2. Explains why it matters to the local government unit
3. Identifies the affected stakeholders
4. Sets up the need for legislative action

Keep it professional and concise (2-3 paragraphs)."""

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            
            return {
                "success": True,
                "problem_statement": response.text
            }
            
        except Exception as e:
            return {
                "error": f"Failed to draft problem statement: {str(e)}"
            }

# Create a singleton instance
ai_service = AIService()
