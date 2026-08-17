import torch
import torch.nn.functional as F


class ProfileComparator:

    def compare(self, reference_profile, assignment_profile):

        ref = torch.tensor(
            reference_profile["writer_vector"],
            dtype=torch.float32
        )

        ass = torch.tensor(
            assignment_profile["writer_vector"],
            dtype=torch.float32
        )

        similarity = F.cosine_similarity(
            ref.unsqueeze(0),
            ass.unsqueeze(0)
        )

        return float(similarity.item())