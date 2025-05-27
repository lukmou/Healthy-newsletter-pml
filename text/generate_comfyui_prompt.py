import os
import argparse
import re

def parse_args():
    parser = argparse.ArgumentParser(description="Generate positive and negative ComfyUI prompts from RAG output")
    parser.add_argument('--input_file', required=True, type=str, help="Path to RAG output text file")
    parser.add_argument('--output_file', type=str, help="File to save both prompts (positive and negative)")
    parser.add_argument('--print_only', action='store_true', help="Print prompts instead of saving")
    return parser.parse_args()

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

def save_or_print(prompts, path=None, print_only=False):
    positive_prompt, negative_prompt = prompts
    if print_only or path is None:
        print("Positive Prompt:\n", positive_prompt, "\n")
        print("Negative Prompt:\n", negative_prompt)
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write("Positive Prompt:\n")
            f.write(positive_prompt + "\n\n")
            f.write("Negative Prompt:\n")
            f.write(negative_prompt + "\n")
        print(f"Saved prompts to: {path}")

def main():
    args = parse_args()

    with open(args.input_file, "r", encoding="utf-8") as f:
        rag_text = f.read()

    prompts = generate_prompts(rag_text)

    base = os.path.splitext(args.input_file)[0]
    output_file = args.output_file or f"{base}_comfyui_prompt.txt"

    save_or_print(prompts, output_file, args.print_only)

if __name__ == "__main__":
    main()
