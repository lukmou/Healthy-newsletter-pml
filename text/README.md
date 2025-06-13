# Text Generation

Scripts to generate a healthy meal newsletter based on a user's health data.

### Instructions
1. Install Ollama (https://ollama.com)
2. Create and activate virtual environment
    - Run `python3 -m venv env` 
    - Run `source env/bin/activate`
3. Install dependencies
    - Run `pip install -r requirements.txt`
4. Navigate into `/text` to find necessary scripts
<<<<<<< HEAD
    - Run `./generate_text.py ./data/example_data_file.txt` to generate newsletters without RAG
    - Run `./generate_text_rag.py ./data/example_data_file.txt` to generate newsletters with RAG
=======
    - Run `./generate_text.sh ./data/example_data_file.txt` to generate newsletters without RAG
    - Run `./generate_text_rag.sh ./data/example_data_file.txt` to generate newsletters with RAG
>>>>>>> main
5. Responses appear in `/responses` or `/rag_responses` respectively
6. Add data files to `./data` if needed