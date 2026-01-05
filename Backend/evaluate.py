import os
from tqdm import tqdm
import nltk
from nltk.translate.bleu_score import corpus_bleu
from nltk.tokenize import word_tokenize
from nltk.translate.meteor_score import meteor_score
from caption_model import generate_caption

# Download required NLTK data
nltk.download("wordnet")

# ✅ Correct paths (based on your system)
IMAGE_DIR = r"C:\mini-DiCO\Data\Flickr8k\Images"
CAPTION_FILE = r"C:\mini-DiCO\Data\Flickr8k\captions.txt"

# Load ground-truth captions
ground_truth = {}

with open(CAPTION_FILE, "r", encoding="utf-8") as f:
    next(f)  # skip header: image,caption
    for line in f:
        image, caption = line.strip().split(",", 1)
        ground_truth.setdefault(image, []).append(caption)

# Use small subset for speed
image_ids = list(ground_truth.keys())[:100]

references = []
hypotheses = []

print("🔄 Generating captions...")

for image_id in tqdm(image_ids):
    img_path = os.path.join(IMAGE_DIR, image_id)

    if not os.path.exists(img_path):
        continue

    predicted_caption = generate_caption(img_path)

    references.append([c.split() for c in ground_truth[image_id]])
    hypotheses.append(predicted_caption.split())

# BLEU score
bleu = corpus_bleu(references, hypotheses)

# METEOR score
meteor = sum(
    meteor_score(
        [word_tokenize(ref) for ref in ground_truth[img_id]],
        word_tokenize(" ".join(hypotheses[i]))
    )
    for i, img_id in enumerate(image_ids)
) / len(image_ids)


print("\n📊 Evaluation Results")
print("BLEU score   :", round(bleu, 4))
print("METEOR score :", round(meteor, 4))
