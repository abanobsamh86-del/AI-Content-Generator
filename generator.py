import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

ai_engine = genai.GenerativeModel('gemini-1.5-flash')

def generate_social_post(topic):
    """
    Generates a creative social media post with relevant hashtags.
    """
    prompt = f"""
    You are an expert social media manager. Write an engaging post for LinkedIn about: "{topic}".
    
    Format:
    1. A catchy headline.
    2. The main post body (professional yet engaging).
    3. Three relevant hashtags at the end.
    """
    
    response = ai_engine.generate_content(prompt)
    return response.text

if __name__ == "__main__":
    print("--- AI Content Generator System ---")
    user_topic = input("Enter the topic for your post: ")
    
    if user_topic:
        print("\n--- Generating Creative Content ---\n")
        print(generate_social_post(user_topic))
    else:
        print("Please enter a valid topic.")