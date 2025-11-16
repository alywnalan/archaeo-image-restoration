"""
Simple Image Restoration Module - No PyTorch Required
Uses Pillow and OpenCV-free image processing for denoising and enhancement.
"""

import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from io import BytesIO
import base64
from typing import Tuple, Union


class SimpleRestoration:
    """Fast image restoration without deep learning."""
    
    def __init__(self):
        self.name = "SimpleRestoration"
        self.version = "1.0"
    
    def denoise(self, image_array: np.ndarray, strength: int = 5) -> np.ndarray:
        """Remove noise using bilateral-like filtering."""
        try:
            # Convert to PIL Image
            if len(image_array.shape) == 2:
                img = Image.fromarray(image_array, mode='L')
            else:
                img = Image.fromarray(image_array, mode='RGB')
            
            # Apply median filter for noise reduction
            for _ in range(strength // 2):
                img = img.filter(ImageFilter.MedianFilter(size=3))
            
            # Apply slight blur to smooth artifacts
            img = img.filter(ImageFilter.GaussianBlur(radius=1.5))
            
            return np.array(img)
        except Exception as e:
            print(f"Denoising error: {e}")
            return image_array
    
    def enhance_contrast(self, image_array: np.ndarray, factor: float = 1.5) -> np.ndarray:
        """Enhance image contrast."""
        try:
            if len(image_array.shape) == 2:
                img = Image.fromarray(image_array, mode='L')
            else:
                img = Image.fromarray(image_array, mode='RGB')
            
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(factor)
            
            return np.array(img)
        except Exception as e:
            print(f"Contrast enhancement error: {e}")
            return image_array
    
    def enhance_sharpness(self, image_array: np.ndarray, factor: float = 2.0) -> np.ndarray:
        """Enhance image sharpness."""
        try:
            if len(image_array.shape) == 2:
                img = Image.fromarray(image_array, mode='L')
            else:
                img = Image.fromarray(image_array, mode='RGB')
            
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(factor)
            
            return np.array(img)
        except Exception as e:
            print(f"Sharpness enhancement error: {e}")
            return image_array
    
    def enhance_brightness(self, image_array: np.ndarray, factor: float = 1.1) -> np.ndarray:
        """Enhance image brightness."""
        try:
            if len(image_array.shape) == 2:
                img = Image.fromarray(image_array, mode='L')
            else:
                img = Image.fromarray(image_array, mode='RGB')
            
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(factor)
            
            return np.array(img)
        except Exception as e:
            print(f"Brightness enhancement error: {e}")
            return image_array
    
    def enhance_color(self, image_array: np.ndarray, factor: float = 1.3) -> np.ndarray:
        """Enhance color saturation."""
        try:
            if len(image_array.shape) == 2:
                return image_array  # Can't enhance color on grayscale
            
            img = Image.fromarray(image_array, mode='RGB')
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(factor)
            
            return np.array(img)
        except Exception as e:
            print(f"Color enhancement error: {e}")
            return image_array
    
    def remove_scratches(self, image_array: np.ndarray) -> np.ndarray:
        """Remove scratches and minor artifacts."""
        try:
            if len(image_array.shape) == 2:
                img = Image.fromarray(image_array, mode='L')
            else:
                img = Image.fromarray(image_array, mode='RGB')
            
            # Apply morphological-like operations using filters
            for _ in range(2):
                img = img.filter(ImageFilter.MedianFilter(size=5))
            
            return np.array(img)
        except Exception as e:
            print(f"Scratch removal error: {e}")
            return image_array
    
    def restore(self, image_array: np.ndarray, denoise: bool = True, 
                enhance: bool = True, strength: int = 5) -> np.ndarray:
        """
        Apply full restoration pipeline.
        
        Args:
            image_array: Input image as numpy array
            denoise: Whether to apply denoising
            enhance: Whether to apply enhancement
            strength: Strength of denoising (1-10)
        
        Returns:
            Restored image array
        """
        try:
            result = image_array.copy()
            
            if denoise:
                result = self.denoise(result, strength=strength)
                result = self.remove_scratches(result)
            
            if enhance:
                result = self.enhance_contrast(result, factor=1.3)
                result = self.enhance_sharpness(result, factor=1.5)
                
                if len(result.shape) == 3:  # Color image
                    result = self.enhance_color(result, factor=1.2)
                
                result = self.enhance_brightness(result, factor=1.05)
            
            # Ensure output is in valid range
            result = np.clip(result, 0, 255).astype(np.uint8)
            
            return result
        except Exception as e:
            print(f"Restoration error: {e}")
            return image_array.astype(np.uint8)


def array_to_pil(arr: np.ndarray) -> Image.Image:
    """Convert numpy array to PIL Image."""
    if len(arr.shape) == 2:
        return Image.fromarray(arr, mode='L')
    else:
        arr = np.clip(arr, 0, 255).astype(np.uint8)
        return Image.fromarray(arr, mode='RGB')


def pil_to_array(img: Image.Image) -> np.ndarray:
    """Convert PIL Image to numpy array."""
    return np.array(img)


def array_to_base64(arr: np.ndarray) -> str:
    """Convert numpy array to base64 string."""
    img = array_to_pil(arr)
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    img_base64 = base64.b64encode(buffer.getvalue()).decode()
    return f"data:image/png;base64,{img_base64}"


# Global instance
restoration = SimpleRestoration()
