from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class StoryEngine:

    def generate_story(self, input_data):
        name = input_data["characterName"]
        theme = input_data["theme"]
        char_type = input_data["characterType"]
        pages = input_data.get("pages", 3)

        prompt = f"""
Create a children's picture book story.

Character: {name}
Theme: {theme}
Type: {char_type}

Generate exactly {pages} short sentences.
Each sentence = one page.
Return only sentences, one per line.
"""

        print("📡 CALLING OPENAI...")

        res = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        print("✅ OPENAI RESPONSE")

        text = res.choices[0].message.content

        story = [s.strip() for s in text.split("\n") if s.strip()]

        return story[:pages]
