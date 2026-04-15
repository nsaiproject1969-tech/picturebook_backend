from app.services.story_engine import StoryEngine
from app.services.image_engine import ImageEngine

class JobOrchestrator:
    async def generate_story(self, data):
        story_engine = StoryEngine()
        story = story_engine.generate_story(data)

        return {
            "story": story,
            "status": "story_ready"
        }
    async def generate_images(self, data, story):
        image_engine = ImageEngine()

        print("📖 STORY GENERATED:", story)

        # ✅ CHARACTER LOCK (VERY IMPORTANT)
        character_base = f"""
        Character:
        {data['characterName']}, a {data['characterType']}

        """

        # ✅ STYLE LOCK (MATCH YOUR IMAGE)
        style_block = """
        Style:

            children's storybook illustration,
            soft watercolor painting,
            anime-inspired character,
            big expressive eyes,
            clean line art,
            soft shading,
            pastel colors,
            warm lighting,
            gentle shadows,
            simple background,
            storybook style,
            high quality illustration

        """


        # ✅ BUILD PROMPTS
        prompts = []
        for line in story:
            prompt_text = f"""
            {character_base}

            Scene:
            {line}

            {style_block}


            """

            prompts.append({
                "prompt": prompt_text,

            })
        print("Prompts generated:", prompts)

        # ✅ GENERATE IMAGES
        images = []

        for i, prompt in enumerate(prompts):
            try:
                url = image_engine.generate_image(prompt)

                images.append({
                    "url": url,
                    "page": i + 1
                })

            except Exception as e:
                print("❌ Image generation failed:", e)

                images.append({
                    "url": "https://picsum.photos/300/300",
                    "page": i + 1
                })

        return {
            "story": story,
            "images": images,
            "status": "completed"
        }
