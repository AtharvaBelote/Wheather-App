import customtkinter as ctk
from PIL import Image, ImageTk
import urllib.request
from io import BytesIO

class LoadImage:
    def __init__(self, url):
        self.URL = url
    def load_image_from_url(url, size=(50, 50)):
        # Fetch the image from the URL
        with urllib.request.urlopen(url) as response:
            raw_data = response.read()
        # Open the image using PIL
        image = Image.open(BytesIO(raw_data))
        # Resize the image if needed
        image = image.resize(size, Image.Resampling.LANCZOS)
        # Convert to PhotoImage for CustomTkinter
        return ctk.CTkImage(image, size=size)

    # Define the image URL

    def load(self):
        # Load the image from URL
        self.image = self.load_image_from_url(self.URL, size=(50, 50)) 