import torch
import torch.nn as nn
from torchvision import models


class HandwritingEncoder:

    def __init__(self):

        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)

        model.fc = nn.Identity()

        model.eval()

        model.to(self.device)

        self.model = model