#!/bin/bash

DATA_FILE=$1
OUTPUT_DIR="./rag_responses"

if [ -z "$DATA_FILE" ]; then
  echo "Usage: $0 path/to/data.txt"
  exit 1
fi

python3 generate_text_rag.py \
  --base_model "llama3.2" \
  --system_prompt "./settings/system.txt" \
  --temperature 0.3 \
  --doc_dir "./scraper/recipes" \
  --embedding_model "nomic-embed-text" \
  --data_file "$DATA_FILE" \
  --output_dir "$OUTPUT_DIR"

BASE_NAME=$(basename "$DATA_FILE" .txt)
RAG_RESPONSE="$OUTPUT_DIR/${BASE_NAME}_rag_response.md"
COMFYUI_PROMPT="$OUTPUT_DIR/${BASE_NAME}_comfyui_prompt.txt"

python3 generate_comfyui_prompt.py \
  --input_file "$RAG_RESPONSE" \
  --output_file "$COMFYUI_PROMPT"

echo "Done. Newsletter and ComfyUI prompt generated."
