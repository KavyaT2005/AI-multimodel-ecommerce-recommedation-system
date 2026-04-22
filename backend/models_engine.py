import numpy as np
import torch
import torchvision.models as models
import torchvision.transforms as transforms
from sentence_transformers import SentenceTransformer

# --------------------------
# 1. Image Embedder (ResNet-18)
# --------------------------
class ImageEmbedder:
    def __init__(self):
        # Load a pre-trained ResNet-18
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
        # Remove the final classification layer to get 512-dim embedding
        self.model.fc = torch.nn.Identity()
        self.model.eval()
        self.model.to(self.device)
        
        # Standard ImageNet normalization
        self.preprocess = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])

    def get_embedding(self, pil_image):
        if pil_image is None:
            return np.zeros(512, dtype=np.float32)
        try:
            # checks if the image is already in the standard 3-channel format.
            if pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
            input_tensor = self.preprocess(pil_image)
            input_batch = input_tensor.unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                output = self.model(input_batch)
            embedding = output.cpu().numpy()[0]
            # Normalize embedding
            norm = np.linalg.norm(embedding) + 1e-8
            return (embedding / norm).astype(np.float32)
        except Exception as e:
            print(f"Error embedding image: {e}")
            return np.zeros(512, dtype=np.float32)


# --------------------------
# 2. Text Embedder (Sentence-BERT)
# --------------------------
class TextEmbedder:
    def __init__(self):
        # all-MiniLM-L6-v2 outputs a 384-dimensional vector
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = SentenceTransformer('all-MiniLM-L6-v2', device=self.device)

    def get_embedding(self, text: str):
        if not text:
            return np.zeros(384, dtype=np.float32)
        embedding = self.model.encode(text)
        # Normalize
        norm = np.linalg.norm(embedding) + 1e-8
        return (embedding / norm).astype(np.float32)


# --------------------------
# 3. Contextual Bandit (Thompson Sampling)
# --------------------------
class RLBanditEngine:
    def __init__(self):
        self.weights = {
            "image": 0.33,
            "text": 0.33,
            "session": 0.34
        }
        # Beta distribution parameters for TS (alpha, beta) for each arm
        self.beta_params = {
            "image": [1.0, 1.0],
            "text": [1.0, 1.0],
            "session": [1.0, 1.0]
        }

    def get_weights(self):
        # Sample from beta distribution
        ts_weights = {}
        for key in ["image", "text", "session"]:
            alpha, beta = self.beta_params[key]
            # Thompson sampling
            ts_weights[key] = np.random.beta(alpha, beta)
            
        # Normalize to sum to 1
        total = sum(ts_weights.values()) + 1e-8
        for k in ts_weights:
            ts_weights[k] /= total
            
        # Update the weights attribute for analytics
        self.weights = ts_weights.copy()
        return [ts_weights["image"], ts_weights["text"], ts_weights["session"]]

    def update(self, arm_index: int, reward: int):
        keys = ["image", "text", "session"]
        key = keys[arm_index]

        if reward == 1:
            self.beta_params[key][0] += 1.0 # Success
        else:
            self.beta_params[key][1] += 1.0 # Failure