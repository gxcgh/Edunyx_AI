from PIL import Image, ImageDraw, ImageFont
import os

class VisualService:
    def __init__(self):
        # In a real environment, we'd load a specifically curated font
        self.font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        
    def generate_slide(self, text: str, output_path: str, width: int = 1920, height: int = 1080):
        # Create a gradient or solid background
        img = Image.new('RGB', (width, height), color=(30, 30, 30))
        draw = ImageDraw.Draw(img)
        
        # Load font
        try:
            font = ImageFont.truetype(self.font_path, 60)
        except:
            font = ImageFont.load_default()
            
        # Draw text (simplified centering)
        text_bbox = draw.textbbox((0, 0), text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        draw.text((x, y), text, fill=(255, 255, 255), font=font)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        img.save(output_path)
        return output_path

visual_service = VisualService()
