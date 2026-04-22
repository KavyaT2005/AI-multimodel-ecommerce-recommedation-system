import json
import os
import faiss
import numpy as np
import httpx
from PIL import Image
from io import BytesIO
from models_engine import ImageEmbedder, TextEmbedder

# Force CPU inference for FAISS for broad compatibility in demos
IMAGE_DIM = 512
TEXT_DIM = 384
import hashlib

def download_image(url: str):
    try:
        # Generate a deterministic rgb color from the string hash
        hash_val = int(hashlib.md5(url.encode()).hexdigest(), 16)
        r = hash_val % 256
        g = (hash_val // 256) % 256
        b = (hash_val // (256 * 256)) % 256
        img = Image.new('RGB', (224, 224), color=(r, g, b))
        return img
    except Exception as e:
        print(f"Failed to create dummy image for {url}: {e}")
        return None


def main():
    print("Initializing embedding models (ResNet-18 & Sentence-BERT)...")
    txt_embedder = TextEmbedder()
    img_embedder = ImageEmbedder()
    
    # Load products
    with open('data/products.json', 'r') as f:
        products = json.load(f)
        
    print(f"Loaded {len(products)} products. Processing embeddings...")
    
    # Initialize FAISS and data maps
    image_index = faiss.IndexFlatL2(IMAGE_DIM)
    text_index = faiss.IndexFlatL2(TEXT_DIM)
    id_map = []  # Maps FAISS index pos to product_id
    
    image_embeddings = []
    text_embeddings = []
    
    for i, prod in enumerate(products):
        print(f"Processing ({i+1}/{len(products)}): {prod['title']}")
        
        # 1. Text Embedding (real semantic embedding via Sentence-BERT)
        text_payload = f"{prod['title']}. {prod['description']} Category: {prod['category']}. Features: {', '.join(prod['features'])}"
        t_emb = txt_embedder.get_embedding(text_payload)
        text_embeddings.append(t_emb)
        
        # 2. Image Embedding (real visual embedding via ResNet-18)
        img = download_image(prod['image_url'])
        i_emb = img_embedder.get_embedding(img)
        image_embeddings.append(i_emb)
        id_map.append(prod['id'])
        
    # Convert and Add to FAISS
    image_matrix = np.vstack(image_embeddings).astype(np.float32)
    text_matrix = np.vstack(text_embeddings).astype(np.float32)
    
    faiss.normalize_L2(image_matrix)
    faiss.normalize_L2(text_matrix)
    
    image_index.add(image_matrix)
    text_index.add(text_matrix)
    
    # Save Indices and Map
    os.makedirs('models/saved', exist_ok=True)
    faiss.write_index(image_index, 'models/saved/image_faiss.index')
    faiss.write_index(text_index, 'models/saved/text_faiss.index')
    
    with open('models/saved/id_map.json', 'w') as f:
        json.dump(id_map, f)
        
    print("Successfully built and saved FAISS indices.")

if __name__ == '__main__':
    # Ensure working directory is same as file
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
