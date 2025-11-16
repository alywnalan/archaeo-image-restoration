"""
Multi-Format File Converter
Supports PDF, DOCX, DOC, TXT, PNG, JPG, GIF, BMP, TIFF
Converts documents to images for processing
"""

import os
from typing import Tuple, List, Optional
from PIL import Image
import io
import base64


class MultiFormatConverter:
    """Convert multiple file formats to processable images."""
    
    def __init__(self):
        # Minimal initializer; actual conversion methods implemented below
        pass

    def convert_image(self, file_content: bytes, filename: str) -> Tuple[Image.Image, str]:
        """Convert image bytes to a PIL Image and return (image, type)."""
        try:
            img = Image.open(io.BytesIO(file_content)).convert('RGB')
            return img, 'image'
        except Exception as e:
            print(f"Image conversion error: {e}")
            return self._create_placeholder_image(f"Image error: {e}"), 'image'

    def convert_pdf(self, file_content: bytes) -> List[Image.Image]:
        """Convert PDF bytes to list of PIL Images (using pdf2image if available)."""
        try:
            try:
                from pdf2image import convert_from_bytes
                pages = convert_from_bytes(file_content)
                return [p.convert('RGB') for p in pages]
            except Exception as e:
                print(f"pdf2image not available or error: {e}")
                # Fallback: return a placeholder page indicating PDF support missing
                return [self._create_placeholder_image('PDF conversion requires pdf2image')]
        except Exception as e:
            print(f"PDF conversion error: {e}")
            return [self._create_placeholder_image(f"Error: {e}")]

    def convert_docx(self, file_content: bytes) -> List[Image.Image]:
        """Convert DOCX bytes into ordered list of pages (text pages and embedded images)."""
        try:
            import zipfile
            import xml.etree.ElementTree as ET

            z = zipfile.ZipFile(io.BytesIO(file_content))

            # Read relationships to map rId -> target
            rels = {}
            try:
                rels_xml = z.read('word/_rels/document.xml.rels')
                rels_root = ET.fromstring(rels_xml)
                for rel in rels_root.findall('{http://schemas.openxmlformats.org/package/2006/relationships}Relationship'):
                    rid = rel.get('Id')
                    target = rel.get('Target')
                    rels[rid] = target
            except KeyError:
                rels = {}

            # Read document.xml
            doc_xml = z.read('word/document.xml')
            ns = {
                'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
                'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
                'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
                'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture'
            }
            root = ET.fromstring(doc_xml)
            body = root.find('w:body', ns)

            pages: List[Image.Image] = []
            text_buffer = []

            def flush_text_buffer():
                nonlocal text_buffer
                if text_buffer:
                    pages.extend(self._create_text_images('\n'.join(text_buffer)))
                    text_buffer = []

            # Iterate top-level children in body to preserve sequence
            for child in list(body):
                tag = child.tag
                # Paragraph
                if tag == '{%s}p' % ns['w']:
                    # Check if paragraph contains drawing/image
                    drawing = child.find('.//w:drawing', ns)
                    pict = child.find('.//w:pict', ns)
                    # Extract paragraph text
                    texts = [t.text for t in child.findall('.//w:t', ns) if t.text]
                    para_text = ''.join(texts).strip()
                    if para_text:
                        text_buffer.append(para_text)

                    if drawing is not None or pict is not None:
                        # flush text before inserting image
                        flush_text_buffer()

                        # find the blip embed id
                        blip = child.find('.//a:blip', ns)
                        if blip is None:
                            # try picture namespace
                            blip = child.find('.//pic:blipFill//a:blip', ns)

                        if blip is not None:
                            rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                            if rid and rid in rels:
                                target = rels[rid]
                                # Normalize target path
                                target_path = os.path.join('word', target).replace('\\', '/')
                                try:
                                    data = z.read(target_path)
                                    img = Image.open(io.BytesIO(data)).convert('RGB')
                                    pages.append(img)
                                except Exception as e:
                                    pages.append(self._create_placeholder_image(f"Image extract error: {e}"))
                        else:
                            # no blip found, append placeholder
                            pages.append(self._create_placeholder_image('Embedded image'))

                else:
                    # For other elements (tables etc.) try to extract text
                    texts = [t.text for t in child.findall('.//w:t', ns) if t.text]
                    para_text = ''.join(texts).strip()
                    if para_text:
                        text_buffer.append(para_text)

            # flush remaining text
            flush_text_buffer()

            # If no pages were produced, fall back to a single text image
            if not pages:
                return [self._create_text_image('')]

            return pages
        except Exception as e:
            print(f"DOCX conversion error: {e}")
            return [self._create_placeholder_image(f"Error: {str(e)}")]

    def convert_doc(self, file_content: bytes) -> List[Image.Image]:
        """Basic DOC conversion fallback. Suggests converting to DOCX if libraries are missing."""
        try:
            # Try python-docx if available by reading as a docx archive fallback
            try:
                from docx import Document
                doc = Document(io.BytesIO(file_content))
                texts = []
                for p in doc.paragraphs:
                    texts.append(p.text)
                return self._create_text_images('\n'.join(texts))
            except ImportError:
                return [self._create_placeholder_image("DOC file detected\n\nFor .doc support:\npip install python-docx doc2docx")]
        except Exception as e:
            print(f"DOC conversion error: {e}")
            return [self._create_placeholder_image(f"Error converting DOC: {str(e)}")]

    def is_supported(self, filename: str) -> bool:
        """Return True if the filename extension is supported by the converter."""
        ext = os.path.splitext(filename)[1].lower()
        return ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.tif', '.webp',
                       '.pdf', '.docx', '.doc', '.txt', '.odt']
    
    def convert_text(self, file_content: bytes) -> List[Image.Image]:
        """Convert text file to image."""
        try:
            text = file_content.decode('utf-8', errors='ignore')
            return [self._create_text_image(text)]
        except Exception as e:
            print(f"Text conversion error: {e}")
            return [self._create_placeholder_image(f"Error: {str(e)}")]
    
    def _create_text_image(self, text: str, width: int = 1200, height: int = 1600) -> Image.Image:
        """Create image from text content."""
        try:
            # Reuse the paginated creator and return the first page
            pages = self._create_text_images(text, width=width, height=height)
            return pages[0]
        except Exception as e:
            print(f"Text image creation error: {e}")
            return self._create_placeholder_image("Document content")

    def _create_text_images(self, text: str, width: int = 1200, height: int = 1600,
                            margin: int = 50, font_size: int = 20, line_spacing: int = 28,
                            chars_per_line: int = 100) -> List[Image.Image]:
        """Create one or more images from long text by paginating lines across pages.

        Returns a list of PIL Image pages.
        """
        try:
            from PIL import ImageDraw, ImageFont

            # Prepare font
            try:
                font = ImageFont.truetype("arial.ttf", font_size)
            except:
                font = ImageFont.load_default()

            # Build lines with simple wrapping
            lines = []
            for paragraph in text.split('\n'):
                if paragraph.strip() == '':
                    lines.append('')
                else:
                    # naive wrap by characters to avoid dependency on textwrap measuring
                    p = paragraph
                    while p:
                        lines.append(p[:chars_per_line])
                        p = p[chars_per_line:]

            pages: List[Image.Image] = []
            current_lines: List[str] = []
            y = margin
            # Estimate usable height
            usable_height = height - (2 * margin)

            for line in lines:
                # If adding this line would exceed page, flush to new page
                if (len(current_lines) + 1) * line_spacing > usable_height:
                    # render current_lines to image
                    img = Image.new('RGB', (width, height), color='white')
                    draw = ImageDraw.Draw(img)
                    yy = margin
                    for l in current_lines:
                        draw.text((margin, yy), l, fill='black', font=font)
                        yy += line_spacing
                    pages.append(img)
                    current_lines = []

                current_lines.append(line)

            # Flush remaining lines
            if current_lines:
                img = Image.new('RGB', (width, height), color='white')
                draw = ImageDraw.Draw(img)
                yy = margin
                for l in current_lines:
                    draw.text((margin, yy), l, fill='black', font=font)
                    yy += line_spacing
                pages.append(img)

            if not pages:
                # Ensure at least one page
                pages.append(Image.new('RGB', (width, height), color='white'))

            return pages
        except Exception as e:
            print(f"Paged text image creation error: {e}")
            return [self._create_placeholder_image("Document content")] 
    
    def _create_placeholder_image(self, message: str) -> Image.Image:
        """Create placeholder image with message."""
        try:
            from PIL import ImageDraw, ImageFont
            
            image = Image.new('RGB', (800, 400), color='lightgray')
            draw = ImageDraw.Draw(image)
            
            try:
                font = ImageFont.truetype("arial.ttf", 24)
            except:
                font = ImageFont.load_default()
            
            lines = message.split('\n')
            y = 50
            for line in lines:
                draw.text((50, y), line, fill='black', font=font)
                y += 40
            
            return image
        except:
            # Ultimate fallback
            return Image.new('RGB', (400, 200), color='white')
    
    def convert_file(self, file_content: bytes, filename: str) -> Tuple[List[Image.Image], str]:
        """
        Main conversion method.
        
        Args:
            file_content: File bytes
            filename: Original filename with extension
        
        Returns:
            Tuple of (list of PIL Images, file type)
        """
        try:
            ext = os.path.splitext(filename)[1].lower()
            
            if not self.is_supported(filename):
                raise ValueError(f"Unsupported file format: {ext}")
            
            # Convert based on extension
            if ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.tif', '.webp']:
                image, ftype = self.convert_image(file_content, filename)
                return [image], ftype
            
            elif ext == '.pdf':
                images = self.convert_pdf(file_content)
                return images, 'pdf'
            
            elif ext == '.docx':
                images = self.convert_docx(file_content)
                return images, 'docx'
            
            elif ext == '.doc':
                images = self.convert_doc(file_content)
                return images, 'doc'
            
            elif ext in ['.txt', '.odt']:
                images = self.convert_text(file_content)
                return images, 'text'
            
            else:
                raise ValueError(f"Unknown file format: {ext}")
        
        except Exception as e:
            print(f"File conversion error: {e}")
            # Return placeholder
            return [self._create_placeholder_image(f"Error: {str(e)}")], 'error'


# Global instance
converter = MultiFormatConverter()
