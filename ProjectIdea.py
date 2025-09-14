
import google.generativeai as genai

# Configure with your Gemini API key
genai.configure(api_key="AIzaSyCHzabKrSDyfJu4fNewhajKSefmOgykRqc")

# Load the model
model = model = genai.GenerativeModel("gemini-1.5-flash")

def generate_project_ideas(domain, difficulty="beginner", count=3):
    prompt = f"""
    Suggest {count} unique {difficulty}-level project ideas in the domain of {domain}.
    For each idea provide:
    1. Project Title
    2. Short Description
    3. Tools/Technologies Required
    4. Why it's useful
    Format clearly.
    """
    response = model.generate_content(prompt)
    return response.text

# Example usage
if __name__ == "__main__":
    domain = input("Enter domain (e.g., AI, Embedded, EV, Web Dev): ")
    difficulty = input("Enter difficulty (beginner/intermediate/advanced): ")
    ideas = generate_project_ideas(domain, difficulty, count=5)
    print("\nGenerated Project Ideas:\n")
    print(ideas)
