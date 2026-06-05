from PIL import Image, ImageFilter, ImageEnhance, ImageOps
import os


def load_image(path):
    return Image.open(path)

def show_image(image):
    path = "najaf_gr.jpg"
    image.show(path)
    os.system(f"xdg-open {path}")
    
def grayscale_image(image):
    return image.convert("L")

def save_image(image, path):
    image.save(path)

def resize_image(image, width, height):
    return image.resize( (width, height) )

def rotate_image(image, angle):
    return image.rotate(angle, expand=True)

def crop_image(image, x, y, width, height):
    return image.crop((x, y, x + width, y + height))

def blur_image(image):
    return image.filter(ImageFilter.BLUR)

def brightness_image(image, factor):
    enhancer = ImageEnhance.Brightness(image)
    return enhancer.enhance(factor)

def contrast_image(image, factor):
    enhancer = ImageEnhance.Contrast(image)
    return enhancer.enhance(factor)

def sharpen_image(image, factor):
    enhancer = ImageEnhance.Sharpness(image)
    return enhancer.enhance(factor)

def edge_detect_image(image):
    return image.filter(ImageFilter.FIND_EDGES)

def threshold_image(image, threshold_value):
    gray = image.convert("L")
    return gray.point( lambda p: 255 if p > threshold_value else 0)