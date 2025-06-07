#!/bin/bash

for file in ./data/combined_data/*.txt; do
    echo "Processing $file..."
    ./generate_text_rag.sh "$file"
done