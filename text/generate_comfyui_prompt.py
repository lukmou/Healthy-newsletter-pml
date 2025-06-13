import os
import re
import argparse

# Reusing your existing extraction functions
def extract_food_type(text):
    match = re.search(r"Type of food:\s*([A-Za-z ]+)", text, re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return None

def extract_features(text):
    bullets = re.findall(r"^\s*[\*\-\+]\s*(.+)$", text, re.MULTILINE)
    filtered = []
    for line in bullets:
        if line and not re.match(r"^(why|tips|disclaimer|note)", line.strip(), re.IGNORECASE):
            filtered.append(line.strip())
    return filtered

def generate_prompts(text):
    food_type = extract_food_type(text)
    if not food_type:
        print("[Warning] Could not find 'Type of food' in input. Using default 'delicious dish'.")
        food_type = "delicious dish"

    features = extract_features(text)
    if not features:
        print("[Warning] No features extracted from input. Using default features.")
        features_text = "fresh ingredients, vibrant flavors"
    else:
        features_text = ", ".join(features)

    positive_prompt = (
        f"Photorealistic close-up of {food_type.lower()}, featuring {features_text}. "
        "Delicious, vibrant colors, natural lighting, appetizing presentation, high detail, sharp focus."
    )

    negative_prompt = (
        "low quality, blurry, bad anatomy, watermark, text, logo, distorted, oversaturated, "
        "underexposed, overexposed, noisy, unnatural colors, artifacts, cropped, poorly drawn"
    )

    return positive_prompt, negative_prompt

def process_all_files(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        match = re.match(r"combined_(\d+)_rag_response\.md", filename)
        if match:
            file_num = match.group(1)
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, f"comfy_prompt_{file_num}.txt")
            
            with open(input_path, 'r', encoding='utf-8') as f:
                text = f.read()
            
            positive, negative = generate_prompts(text)

            with open(output_path, 'w', encoding='utf-8') as out_f:
                out_f.write("positive:" + positive + "\n")
                out_f.write("negative:" + negative + "\n")
            
            print(f"Processed: {filename} -> comfy_prompt_{file_num}.txt")

def main():
    parser = argparse.ArgumentParser(description="Batch process RAG responses to ComfyUI prompts")
    parser.add_argument('--input_dir', required=True, help='Path to rag_responses folder')
    parser.add_argument('--output_dir', required=True, help='Path to output ComfyDataText folder')
    args = parser.parse_args()

    process_all_files(args.input_dir, args.output_dir)

if __name__ == "__main__":
    main()