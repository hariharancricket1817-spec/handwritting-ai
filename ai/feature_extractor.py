import os
import torch
import torch.nn as nn
import timm
from PIL import Image
from torchvision import transforms


class FeatureExtractor:

    def __init__(self):

        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        print(f"Using Device : {self.device}")

        # ----------------------------------
        # ConvNeXt Base
        # ----------------------------------
        self.model = timm.create_model(
            "convnext_base",
            pretrained=True,
            num_classes=0
        )

        self.model.to(self.device)
        self.model.eval()

        # ----------------------------------
        # Image Transform
        # ----------------------------------
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.Grayscale(num_output_channels=3),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])

    def extract(self, image_path):

        image = Image.open(image_path).convert("RGB")

        image = self.transform(image)

        image = image.unsqueeze(0).to(self.device)

        with torch.no_grad():
            embedding = self.model(image)

        embedding = nn.functional.normalize(
            embedding,
            p=2,
            dim=1
        )

        return embedding.squeeze(0).cpu()

    # ----------------------------------
    # Save Embedding
    # ----------------------------------
    def save_embedding(self, embedding, save_path):

        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        torch.save(embedding.cpu(), save_path)

        print(f"\nEmbedding saved successfully:\n{save_path}")