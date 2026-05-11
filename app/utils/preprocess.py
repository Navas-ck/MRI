from PIL import Image
import torchvision.transforms as transforms

transform = transforms.Compose([
    transforms.Resize((224,224)),
    transforms.ToTensor(),
    transforms.Normalize([0.5], [0.5])
])

def preprocess(image_file):
    image = Image.open(image_file).convert("RGB")
    return transform(image).unsqueeze(0)
