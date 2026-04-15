import os
import requests
import time

LEONARDO_API_KEY = os.getenv("LEONARDO_API_KEY")

class ImageEngine:

    def generate_image(self, prompt):
        print("🎨 Generating image for:", prompt)

        # Step 1: Create generation job
        url = "https://cloud.leonardo.ai/api/rest/v1/generations"

        headers = {
            "Authorization": f"Bearer {LEONARDO_API_KEY}",
            "Content-Type": "application/json"
        }
        #"modelId": "e316348f-7773-490e-adcd-46757c738eb7"  # Leonardo Diffusion
        payload = {
            "prompt": prompt["prompt"],
            "num_images": 1,
            "width": 512,
            "height": 512,
            "seed": 1234,
            "modelId": "b2614463-296c-462a-9586-aafdb8f00e36",
            "guidance_scale": 6,
            "num_inference_steps": 28
        }

        res = requests.post(url, json=payload, headers=headers)
        data = res.json()

        generation_id = data["sdGenerationJob"]["generationId"]

        # Step 2: Poll until ready
        status_url = f"https://cloud.leonardo.ai/api/rest/v1/generations/{generation_id}"

        while True:
            status_res = requests.get(status_url, headers=headers)
            status_data = status_res.json()

            status = status_data["generations_by_pk"]["status"]

            if status == "COMPLETE":
                image_url = status_data["generations_by_pk"]["generated_images"][0]["url"]
                print("✅ Image ready:", image_url)
                return image_url

            print("⏳ Waiting for image...")
            time.sleep(2)
