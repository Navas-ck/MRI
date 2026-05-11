import cv2
import numpy as np
from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.image import show_cam_on_image
from .cnn import load_model

model = load_model()
target_layer = model.layer4[-1]

def generate_heatmap(image_tensor, original_img, save_path):
    cam = GradCAM(model=model, target_layers=[target_layer])
    grayscale_cam = cam(image_tensor)[0]
    visualization = show_cam_on_image(original_img, grayscale_cam)
    cv2.imwrite(save_path, visualization)
