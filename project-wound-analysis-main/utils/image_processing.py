import cv2
import numpy as np
from PIL import Image

def preprocess_image(file_path):
    """Preprocess wound image for analysis."""
    try:
        # Read image
        image = cv2.imread(file_path)
        if image is None:
            raise ValueError(f"Could not read image from {file_path}")
        
        # Convert to RGB
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Resize to standard size
        image = cv2.resize(image, (224, 224))
        
        # Normalize pixel values
        image = image.astype(np.float32) / 255.0
        
        return image
    except Exception as e:
        raise Exception(f"Image preprocessing failed: {str(e)}")

def extract_features(image):
    """Extract features from preprocessed image."""
    try:
        features = {}
        
        # Calculate size (area of non-white pixels)
        gray = cv2.cvtColor((image * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
        _, binary = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(largest_contour)
            features['size'] = f"{area:.2f} pixels"
        else:
            features['size'] = "0.00 pixels"
        
        # Calculate color statistics
        r_mean = np.mean(image[:, :, 0])
        g_mean = np.mean(image[:, :, 1])
        b_mean = np.mean(image[:, :, 2])
        features['color'] = f"RGB({r_mean:.2f}, {g_mean:.2f}, {b_mean:.2f})"
        
        # Calculate texture (using Laplacian variance)
        gray_uint8 = (image[:, :, 0] * 255).astype(np.uint8)
        laplacian = cv2.Laplacian(gray_uint8, cv2.CV_64F)
        texture_variance = laplacian.var()
        features['texture'] = f"{texture_variance:.2f}"
        
        return features
    except Exception as e:
        raise Exception(f"Feature extraction failed: {str(e)}")
