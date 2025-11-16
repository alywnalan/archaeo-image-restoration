"""
Simple Image Colorization Module - No PyTorch Required
Uses statistical color inference for grayscale-to-color conversion.
"""

import numpy as np
from PIL import Image, ImageOps
from typing import Tuple
import base64
from io import BytesIO


class SimpleColorization:
    """Fast colorization without deep learning."""
    
    def __init__(self):
        self.name = "SimpleColorization"
        self.version = "1.0"
        # Ancient manuscript color palettes
        self.palettes = self._create_palettes()
    
    def _create_palettes(self) -> dict:
        """Create color palettes for different image types."""
        return {
            'sepia': [(20, 10, 0), (255, 238, 200)],  # Brown tones
            'blueprint': [(0, 50, 100), (100, 200, 255)],  # Blue tones
            'copper': [(184, 115, 51), (255, 200, 100)],  # Copper/gold
            'vintage': [(100, 80, 60), (255, 220, 150)],  # Vintage paper
            'aged': [(80, 70, 50), (255, 240, 200)],  # Aged document
            'natural': [(50, 100, 50), (255, 255, 200)],  # Natural green
        }
    
    def grayscale_to_color_sepia(self, image_array: np.ndarray, intensity: float = 0.7) -> np.ndarray:
        """Convert grayscale to sepia tone."""
        try:
            if len(image_array.shape) == 2:
                gray = image_array
            else:
                # Convert RGB to grayscale
                gray = np.dot(image_array[...,:3], [0.299, 0.587, 0.114])
            
            gray = gray.astype(float) / 255.0
            
            # Sepia tone matrix
            red = gray * 0.393 + gray * 0.769 * intensity
            green = gray * 0.349 + gray * 0.686 * intensity
            blue = gray * 0.272 + gray * 0.534 * intensity
            
            # Normalize
            max_val = max(red.max(), green.max(), blue.max(), 1.0)
            red = (red / max_val * 255).astype(np.uint8)
            green = (green / max_val * 255).astype(np.uint8)
            blue = (blue / max_val * 255).astype(np.uint8)
            
            return np.dstack([red, green, blue])
        except Exception as e:
            print(f"Sepia conversion error: {e}")
            return image_array
    
    def grayscale_to_color_thermal(self, image_array: np.ndarray) -> np.ndarray:
        """Convert grayscale to thermal-like colors."""
        try:
            if len(image_array.shape) == 2:
                gray = image_array
            else:
                gray = np.dot(image_array[...,:3], [0.299, 0.587, 0.114])
            
            gray = gray.astype(float) / 255.0
            
            # Thermal colormap
            red = np.where(gray > 0.5, 1.0, gray * 2.0)
            green = np.where(gray < 0.5, gray * 2.0, 2.0 - gray * 2.0)
            blue = np.where(gray < 0.5, 1.0, (1.0 - gray) * 2.0)
            
            red = (red * 255).astype(np.uint8)
            green = (green * 255).astype(np.uint8)
            blue = (blue * 255).astype(np.uint8)
            
            return np.dstack([red, green, blue])
        except Exception as e:
            print(f"Thermal conversion error: {e}")
            return image_array
    
    def grayscale_to_color_blueprint(self, image_array: np.ndarray) -> np.ndarray:
        """Convert grayscale to blueprint colors."""
        try:
            if len(image_array.shape) == 2:
                gray = image_array
            else:
                gray = np.dot(image_array[...,:3], [0.299, 0.587, 0.114])
            
            gray = gray.astype(float) / 255.0
            
            # Blueprint: dark blue background, light blue text
            red = (gray * 0.2).astype(np.uint8)
            green = (0.3 + gray * 0.7).astype(np.uint8) * 255 // 255
            blue = (0.5 + gray * 0.5).astype(np.uint8) * 255 // 255
            
            return np.dstack([red, green, blue])
        except Exception as e:
            print(f"Blueprint conversion error: {e}")
            return image_array
    
    def enhance_with_color_hint(self, image_array: np.ndarray, 
                               color_hints: Tuple[int, int, int] = (200, 150, 100)) -> np.ndarray:
        """Enhance grayscale with color hints."""
        try:
            if len(image_array.shape) == 2:
                gray = image_array
            else:
                gray = np.dot(image_array[...,:3], [0.299, 0.587, 0.114]).astype(np.uint8)
            
            # Normalize grayscale
            gray_norm = gray.astype(float) / 255.0
            
            # Apply color hints
            red = (gray_norm * color_hints[0]).astype(np.uint8)
            green = (gray_norm * color_hints[1]).astype(np.uint8)
            blue = (gray_norm * color_hints[2]).astype(np.uint8)
            
            return np.dstack([red, green, blue])
        except Exception as e:
            print(f"Color hint error: {e}")
            return image_array
    
    def colorize(self, image_array: np.ndarray, method: str = 'sepia', 
                intensity: float = 0.7) -> np.ndarray:
        """
        Colorize grayscale image.
        
        Args:
            image_array: Input grayscale or color image
            method: Colorization method ('sepia', 'thermal', 'blueprint', 'hint')
            intensity: Intensity of colorization (0.0-1.0)
        
        Returns:
            Colorized RGB image array
        """
        try:
            # If already color, return as-is
            if len(image_array.shape) == 3 and image_array.shape[2] == 3:
                return image_array.astype(np.uint8)
            
            # Apply colorization based on method
            if method == 'sepia':
                return self.grayscale_to_color_sepia(image_array, intensity)
            elif method == 'thermal':
                return self.grayscale_to_color_thermal(image_array)
            elif method == 'blueprint':
                return self.grayscale_to_color_blueprint(image_array)
            elif method == 'hint':
                # Default to copper/gold hint for ancient documents
                return self.enhance_with_color_hint(image_array, (220, 150, 80))
            else:
                return self.grayscale_to_color_sepia(image_array, intensity)
        except Exception as e:
            print(f"Colorization error: {e}")
            return image_array.astype(np.uint8)
    
    def auto_colorize(self, image_array: np.ndarray) -> np.ndarray:
        """Automatically choose best colorization method."""
        try:
            # For ancient documents, use sepia
            return self.colorize(image_array, method='sepia', intensity=0.8)
        except Exception as e:
            print(f"Auto colorize error: {e}")
            return image_array


def array_to_base64(arr: np.ndarray) -> str:
    """Convert numpy array to base64 string."""
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    if len(arr.shape) == 2:
        img = Image.fromarray(arr, mode='L')
    else:
        img = Image.fromarray(arr, mode='RGB')
    
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    img_base64 = base64.b64encode(buffer.getvalue()).decode()
    return f"data:image/png;base64,{img_base64}"


# Global instance
colorizer = SimpleColorization()
