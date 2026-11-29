import math
from PIL import Image, ImageDraw

# 2. Loading Spinner
def create_spinner_gif(filename, size=64, frames=12, dots=8):
    images = []
    for i in range(frames):
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        for d in range(dots):
            angle = 2 * math.pi * (d / dots) + 2 * math.pi * (i / frames)
            x = size // 2 + int(22 * math.cos(angle))
            y = size // 2 + int(22 * math.sin(angle))
            # Fade tail dots
            fade = int(255 * (0.3 + 0.7 * ((d + i) % dots) / dots))
            color = (120, 180, 255, fade) if d == 0 else (180, 190, 200, fade)
            draw.ellipse([x-6, y-6, x+6, y+6], fill=color)
        images.append(img)
    images[0].save(filename, save_all=True, append_images=images[1:], duration=60, loop=0, disposal=2)

if __name__ == "__main__":
    create_spinner_gif("loading_spinner.gif")
    print("GIF created: loading_spinner.gif") 