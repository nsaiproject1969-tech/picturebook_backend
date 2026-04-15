class PromptEngine1:
    def generate_prompts(self, story, input_data):
        name = input_data["characterName"]
        char_type = input_data["characterType"]

        prompts = []

        for page in story:
            prompts.append(
                f"{name}, {char_type}, children's book illustration, {page}, colorful, soft lighting"
            )

        return prompts
