"""
Create placeholder images for Type B questions
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_placeholder_image(question_id, text, filename):
    """Create a placeholder image for Type B questions"""
    
    # Create image
    width, height = 400, 300
    image = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(image)
    
    # Try to use a default font, fallback to basic if not available
    try:
        font = ImageFont.truetype("arial.ttf", 20)
        small_font = ImageFont.truetype("arial.ttf", 14)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # Draw border
    draw.rectangle([0, 0, width-1, height-1], outline='black', width=2)
    
    # Draw title
    title = f"Question {question_id} Image"
    title_bbox = draw.textbbox((0, 0), title, font=font)
    title_width = title_bbox[2] - title_bbox[0]
    draw.text(((width - title_width) // 2, 20), title, fill='black', font=font)
    
    # Draw placeholder text
    placeholder_text = f"[Image Placeholder]\n\n{text}\n\nThis would be an actual\nimage of the food item"
    
    # Split text into lines
    lines = placeholder_text.split('\n')
    y_offset = 80
    
    for line in lines:
        line_bbox = draw.textbbox((0, 0), line, font=small_font)
        line_width = line_bbox[2] - line_bbox[0]
        draw.text(((width - line_width) // 2, y_offset), line, fill='gray', font=small_font)
        y_offset += 25
    
    # Draw decorative elements
    draw.rectangle([50, 50, width-50, height-50], outline='gray', width=1)
    
    # Save image
    image.save(filename)
    print(f"Created placeholder image: {filename}")

def main():
    """Create placeholder images for all Type B questions"""
    
    # Ensure img directory exists
    os.makedirs('img', exist_ok=True)
    
    # Create placeholders for Type B questions
    create_placeholder_image(3, "Traditional Malaysian Dessert", "img/question_3.jpg")
    create_placeholder_image(4, "Popular Malaysian Street Food", "img/question_4.jpg")
    
    print("Placeholder images created successfully!")

if __name__ == "__main__":
    main()
