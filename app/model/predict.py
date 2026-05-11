import torch
import torch.nn.functional as F
from .cnn import load_model

classes = ["glioma", "meningioma", "notumor", "pituitary"]
model = load_model()

def predict(image):
    with torch.no_grad():
        outputs = model(image)
        probs = F.softmax(outputs, dim=1)
        conf, pred = torch.max(probs, 1)
    return classes[pred.item()], float(conf.item())
