"""
Generate sample ancient script images for testing the archaeological processing pipeline.
Creates Latin, Greek, Hebrew, and Egyptian text images.
"""

import os
from PIL import Image, ImageDraw, ImageFont
import numpy as np

def create_sample_images():
    """Create sample images with ancient scripts."""
    os.makedirs('sample_images', exist_ok=True)
    
    # Define samples
    samples = [
        {
            'name': 'latin_sample.png',
            'text': 'TEMPUS FUGIT\nVENI VIDI VICI',
            'description': 'Latin inscription'
        },
        {
            'name': 'greek_sample.png',
            'text': 'ΑΡΧΑΙΟΣ ΚΟΣΜΟΣ\nΦΙΛΟΣΟΦΙΑ',
            'description': 'Ancient Greek text'
        },
        {
            'name': 'hebrew_sample.png',
            'text': 'שלום עולם\nבראשית',
            'description': 'Hebrew text'
        },
        {
            'name': 'mixed_sample.png',
            'text': 'TEMPUS FUGIT\nANCIENT SCRIPT\nRESTORATION',
            'description': 'Mixed script sample'
        }
    ]
    
    for sample in samples:
        # Create image with aged appearance
        img = Image.new('RGB', (800, 400), color=(240, 235, 220))  # Aged paper color
        draw = ImageDraw.Draw(img)
        
        # Add some noise for aged paper effect
        pixels = img.load()
        for i in range(img.width):
            for j in range(img.height):
                if np.random.random() < 0.02:  # 2% noise
                    pixels[i, j] = tuple(max(0, min(255, c + np.random.randint(-10, 10))) 
                                       for c in pixels[i, j])
        
        # Add text
        try:
            # Try to use a nice font; fall back to default if not available
            font = ImageFont.load_default()
        except:
            font = ImageFont.load_default()
        
        # Draw text centered
        text = sample['text']
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (img.width - text_width) // 2
        y = (img.height - text_height) // 2
        
        draw.text((x, y), text, fill=(40, 40, 40), font=font)
        
        # Save
        filepath = os.path.join('sample_images', sample['name'])
        img.save(filepath)
        print(f"✓ Created: {filepath} - {sample['description']}")
    
    print(f"\n✅ Sample images created in 'sample_images/' folder")
    print("You can now upload these to the web interface for testing.")

if __name__ == '__main__':
    create_sample_images()
