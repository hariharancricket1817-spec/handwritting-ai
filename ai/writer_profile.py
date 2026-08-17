import torch
import torch.nn.functional as F


class WriterProfile:

    def build(self, embeddings):

        """
        Creates a writer profile from all line embeddings.

        Input:
        [
            {
                "embedding": tensor(...)
            },
            ...
        ]

        Returns:
        {
            "writer_vector": [...],
            "num_lines": 16
        }
        """

        if len(embeddings) == 0:
            raise ValueError("No embeddings found.")

        vectors = []

        for item in embeddings:
            vectors.append(item["embedding"])

        profile = torch.stack(vectors).mean(dim=0)

        profile = F.normalize(
            profile,
            p=2,
            dim=0
        )

        return {

            "writer_vector": profile.cpu().tolist(),

            "num_lines": len(embeddings)

        }