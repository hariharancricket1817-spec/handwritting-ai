import torch
import torch.nn.functional as F


class HandwritingComparator:

    def compare(self, reference_embeddings, assignment_embeddings):

        page_scores = {}

        for ref in reference_embeddings:

            page = ref["page"]

            ref_vector = ref["embedding"]

            best_score = 0

            for ass in assignment_embeddings:

                if ass["page"] != page:
                    continue

                similarity = F.cosine_similarity(
                    ref_vector.unsqueeze(0),
                    ass["embedding"].unsqueeze(0)
                )

                score = float(similarity.item())

                if score > best_score:
                    best_score = score

            page_scores.setdefault(page, []).append(best_score)

        page_similarity = {}

        all_scores = []

        for page, scores in page_scores.items():

            avg = sum(scores) / len(scores)

            page_similarity[page] = avg

            all_scores.extend(scores)

        overall = sum(all_scores) / len(all_scores)

        return {

            "average_similarity": overall,

            "page_similarity": page_similarity,

            "line_scores": page_scores

        }