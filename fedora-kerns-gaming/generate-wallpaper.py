#!/usr/bin/env python3
"""
Fedora Kerns Gaming Wallpaper Generator
Creates a 1920x1080 PNG with dark carbon gradient and gaming logo

Run: python3 generate-wallpaper.py
Output: wallpaper.png
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor
import math

# Create image
width, height = 1920, 1080
img = Image.new('RGB', (width, height))
draw = ImageDraw.Draw(img)

# Colors
dark1 = ImageColor.getrgb('#0D0D0D')
dark2 = ImageColor.getrgb('#1A1A2E')
cyan = ImageColor.getrgb('#00D2FF')
green = ImageColor.getrgb('#38A169')
white = ImageColor.getrgb('#FFFFFF')
gray = ImageColor.getrgb('#A0AEC0')

# Draw gradient background
for y in range(height):
    ratio = y / height
    r = int(dark1[0] * (1 - ratio) + dark2[0] * ratio)
    g = int(dark1[1] * (1 - ratio) + dark2[1] * ratio)
    b = int(dark1[2] * (1 - ratio) + dark2[2] * ratio)
    draw.line([(0, y), (width, y)], fill=(r, g, b))

# Draw hexagonal grid
hex_size = 60
for x in range(0, width, hex_size * 2):
    for y in range(0, height, hex_size * 2):
        # Hexagon points (regular hexagon, pointy top)
        points = []
        for i in range(6):
            angle = math.pi / 2 + i * math.pi / 3
            px = x + hex_size * math.cos(angle)
            py = y + hex_size * math.sin(angle)
            points.append((px, py))
        # Draw outline
        for i in range(6):
            draw.line([points[i], points[(i+1)%6]], fill=(45, 55, 72, 50), width=1)

# Draw glow effect (large circle with radial gradient)
glow_center = (width // 2, height // 2 - 100)
for radius in range(300, 100, -20):
    opacity = int(30 * (1 - radius / 300))
    draw.ellipse(
        [glow_center[0] - radius, glow_center[1] - radius,
         glow_center[0] + radius, glow_center[1] + radius],
        outline=(0, 210, 255, opacity), width=3
    )

# Draw gaming shield logo
shield_center = (width // 2, height // 2 - 80)
shield_width, shield_height = 200, 240

# Shield outline
shield_points = [
    (shield_center[0] - shield_width//2, shield_center[1] + shield_height//4),
    (shield_center[0], shield_center[1] - shield_height//2),
    (shield_center[0] + shield_width//2, shield_center[1] + shield_height//4),
    (shield_center[0] + shield_width//2, shield_center[1] + shield_height//2),
    (shield_center[0], shield_center[1] + shield_height//1.5),
    (shield_center[0] - shield_width//2, shield_center[1] + shield_height//2)
]
draw.polygon(shield_points, outline=green, width=4, fill=(26, 26, 46, 200))

# Draw crossed swords behind shield
sword_center = shield_center
# Sword 1 (diagonal)
draw.line([(sword_center[0] - 80, sword_center[1] - 60), (sword_center[0] + 80, sword_center[1] + 60)], fill=cyan, width=4)
# Sword 2 (other diagonal)
draw.line([(sword_center[0] + 80, sword_center[1] - 60), (sword_center[0] - 80, sword_center[1] + 60)], fill=cyan, width=4)
# Sword hilts
draw.rectangle([(sword_center[0] - 85, sword_center[1] - 65), (sword_center[0] - 75, sword_center[1] - 55)], fill=green)
draw.rectangle([(sword_center[0] + 75, sword_center[1] - 65), (sword_center[0] + 85, sword_center[1] - 55)], fill=green)
draw.rectangle([(sword_center[0] - 85, sword_center[1] + 55), (sword_center[0] - 75, sword_center[1] + 65)], fill=green)
draw.rectangle([(sword_center[0] + 75, sword_center[1] + 55), (sword_center[0] + 85, sword_center[1] + 65)], fill=green)

# Controller D-pad in center of shield
dpad_center = shield_center
dpad_size = 50
draw.rectangle([
    dpad_center[0] - dpad_size//3, dpad_center[1] - dpad_size,
    dpad_center[0] + dpad_size//3, dpad_center[1] + dpad_size
], fill=green)
draw.rectangle([
    dpad_center[0] - dpad_size, dpad_center[1] - dpad_size//3,
    dpad_center[0] + dpad_size, dpad_center[1] + dpad_size//3
], fill=green)
draw.circle([dpad_center[0], dpad_center[1]], dpad_size//3, fill=cyan)

# Draw text "FEDORA KERNS GAMING"
try:
    # Try to use system font
    font_large = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 56)
    font_small = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 28)
except:
    font_large = ImageFont.load_default()
    font_small = ImageFont.load_default()

# Main title
text_main = "FEDORA KERNS GAMING"
text_bbox = draw.textbbox((0, 0), text_main, font=font_large)
text_width = text_bbox[2] - text_bbox[0]
draw.text((width//2 - text_width//2, height - 120), text_main, fill=green, font=font_large)

# Subtitle
text_sub = "VELOCITY EDITION"
text_bbox = draw.textbbox((0, 0), text_sub, font=font_small)
text_width = text_bbox[2] - text_bbox[0]
draw.text((width//2 - text_width//2, height - 60), text_sub, fill=cyan, font=font_small)

# Save image
img.save("wallpaper.png")
print("Wallpaper generated: wallpaper.png (1920x1080)")
