import torch
import torch.nn as nn


class SiameseNetwork(nn.Module):

    def __init__(self):

        super().__init__()

        self.fc = nn.Sequential(

            nn.Linear(2048,1024),

            nn.ReLU(),

            nn.Dropout(0.3),

            nn.Linear(1024,512),

            nn.ReLU(),

            nn.Linear(512,128)

        )

    def forward_once(self,x):

        return self.fc(x)

    def forward(self,x1,x2):

        out1=self.forward_once(x1)

        out2=self.forward_once(x2)

        return out1,out2