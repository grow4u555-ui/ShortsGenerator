import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_seo_metadata(topic_or_transcript):
    prompt = f"""
    Act as a YouTube SEO expert. 
    Based on this video topic/transcript snippet: "{topic_or_transcript}"
    
    Generate:
    1. A viral, catchy title for a YouTube Short (max 60 chars).
    2. 3 relevant hashtags.
    3. A short, engaging description.
    
    Format the output clearly.
    """
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo", # Cost effective
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.choices[0].message.content