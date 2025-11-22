import os
import base64
from openai import OpenAI

# -----------------------------
# Configuration
# -----------------------------
API_KEY = "YOUR_API_KEY"  # ← Replace this
client = OpenAI(api_key=API_KEY)

# Folder containing images
IMAGE_FOLDER = "images"     # You can rename this folder

# Report file
REPORT_FILE = "captions_report.txt"


# -----------------------------
# Helper: Encode image to Base64
# -----------------------------
def encode_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode("utf-8")


# -----------------------------
# Generate caption for one image
# -----------------------------
def generate_caption(image_path, user_prompt="Describe this image"):
    img_b64 = encode_image(image_path)

    response = client.chat.completions.create(
        model="gpt-4o-mini",  
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": user_prompt},
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{img_b64}"
                    }
                ]
            }
        ]
    )

    caption = response.choices[0].message["content"]
    return caption


# -----------------------------
# Main Program
# -----------------------------
def main():
    print("🔍 Multi-Image AI Captioning Challenge")
    print("--------------------------------------")

    # Ask for user custom prompt
    user_prompt = input("Enter a custom prompt (or press Enter for default): ")
    if user_prompt.strip() == "":
        user_prompt = "Describe this image in detail."

    # Make sure report file is empty initially
    open(REPORT_FILE, "w").close()

    # List images in folder
    images = [f for f in os.listdir(IMAGE_FOLDER) if f.lower().endswith((".png", ".jpg", ".jpeg"))]

    if not images:
        print("❌ No images found in folder:", IMAGE_FOLDER)
        return

    # Process each image
    for img_name in images:
        path = os.path.join(IMAGE_FOLDER, img_name)

        print(f"\n🖼️ Processing: {img_name}")
        caption = generate_caption(path, user_prompt)
        print("→ Caption:", caption)

        # Save to report
        with open(REPORT_FILE, "a", encoding="utf-8") as f:
            f.write(f"\nImage: {img_name}\n")
            f.write(f"Caption: {caption}\n")
            f.write("-" * 40 + "\n")

    print("\n✅ All captions saved in:", REPORT_FILE)


# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    main()
