import os
import torch

from ai.feature_extractor import FeatureExtractor


class LineEmbeddingExtractor:

    def __init__(self):

        self.extractor = FeatureExtractor()

    def process_folder(self, input_folder, output_folder):

        os.makedirs(output_folder, exist_ok=True)

        embeddings = []

        for page in sorted(os.listdir(input_folder)):

            page_folder = os.path.join(input_folder, page)

            if not os.path.isdir(page_folder):
                continue

            save_page = os.path.join(output_folder, page)

            os.makedirs(save_page, exist_ok=True)

            for line in sorted(os.listdir(page_folder)):

                if not line.endswith(".png"):
                    continue

                image_path = os.path.join(page_folder, line)

                embedding = self.extractor.extract(image_path)

                save_path = os.path.join(
                    save_page,
                    line.replace(".png", ".pt")
                )

                torch.save(
                    embedding.cpu(),
                    save_path
                )

                embeddings.append({

                    "page": page,

                    "line": line,

                    "image_path": image_path,

                    "embedding": embedding,

                    "embedding_path": save_path

                })

        return embeddings