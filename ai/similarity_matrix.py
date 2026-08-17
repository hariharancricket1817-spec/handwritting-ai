import torch
import torch.nn.functional as F
import os


class SimilarityMatrix:

    def build(self, reference_folder, assignment_folder):

        reference = []
        assignment = []

        # Load reference embeddings
        for file in sorted(os.listdir(reference_folder)):
            if file.endswith(".pt"):
                emb = torch.load(os.path.join(reference_folder, file))
                reference.append((file, emb))

        # Load assignment embeddings
        for file in sorted(os.listdir(assignment_folder)):
            if file.endswith(".pt"):
                emb = torch.load(os.path.join(assignment_folder, file))
                assignment.append((file, emb))

        matrix = []

        for ref_name, ref_emb in reference:

            row = []

            for ass_name, ass_emb in assignment:

                similarity = F.cosine_similarity(
                    ref_emb.unsqueeze(0),
                    ass_emb.unsqueeze(0)
                ).item()

                row.append({
                    "assignment_line": ass_name,
                    "similarity": float(similarity)
                })

            matrix.append({
                "reference_line": ref_name,
                "matches": row
            })

        return matrix