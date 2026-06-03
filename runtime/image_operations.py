from PIL import Image

def load_image(path):
    return Image.open(path)

def show_image(image):
    image.show()
    
def grayscale_image(image):
    return image.convert("L")
