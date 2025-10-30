import json
import os
from config import DADA_FILE


def load_data():
    if not os.path.exists(DADA_FILE):
        return {}
    with open(DADA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_data(data):
    with open(DADA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)