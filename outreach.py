from groq import Groq
from config import GROQ_API_KEY
import logging

logger = logging.getLogger(__name__)

class OutreachGenerator:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
    
    def generate_message(self, lead):
        logger.info(f"Generating outreach for {lead.company_name}")
        prompt = f"""You are a B2B sales assistant for Pepagora, an SME growth platform.

Write a short personalised outreach email for this lead:
Company: {lead.company_name}
Industry: {lead.industry}
Budget: {lead.budget_range}
Lead Score: {lead.lead_score}

Keep it under 100 words. Be specific to their industry."""

        response = self.client.chat.completions.create(
           model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content