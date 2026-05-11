import torch
import torchvision.models as models
import torch.nn as nn

def load_model():
    model = models.resnet18(pretrained=False)
    model.fc = nn.Linear(model.fc.in_features, 4)
    model.load_state_dict(torch.load("brain_mri_model_updated.pth", map_location="cpu"))
    model.eval()
    return model
    