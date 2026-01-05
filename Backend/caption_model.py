from PIL import Image
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration

# Load model and processor once
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

def generate_caption(image_path: str) -> str:
    """
    Takes image path as input and returns generated caption
    """
    image = Image.open(image_path).convert("RGB")

    inputs = processor(image, return_tensors="pt")
    output = model.generate(**inputs)

    caption = processor.decode(output[0], skip_special_tokens=True)
    return caption

