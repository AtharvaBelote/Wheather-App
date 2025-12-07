from customtkinter import *
from PIL import Image

class WeatherApp:
    root = CTk()
    root.title("My Weather app using Python")
    root.configure(bg_color='white')
    frame1 = CTkFrame(root, fg_color="transparent")
    frame2 = CTkFrame(root, fg_color="transparent")
    imageurl = Image.open("./Assets/Cloud.png")
    locimgloc = Image.open("./Assets/locIcon.png")
    image = CTkImage(light_image=imageurl,
                    dark_image=imageurl,
                    size=(150,100))
    locimg = CTkImage(light_image=locimgloc,
                      dark_image=locimgloc,
                      size=(20,20))

    def __init__(self):
        # Header text
        self.h_text = CTkLabel(self.root, text="My Weather app")

        # Frame 1 Content
        self.img = CTkLabel(self.frame1, image=self.image, text="")
        self.temp_text = CTkLabel(self.frame1, text="--°C/---°F")
        self.img.grid(column=0, row=0)
        self.temp_text.grid(column=1, row=0)

        # Condition text
        self.cond_text = CTkLabel(self.root, text="??")

        # Current location Button
        self.loc_button = CTkButton(self.root, text_color="white", text="Get cutten location", image=self.locimg, compound='left')

        # Or 1
        self.or_text1 = CTkLabel(self.root, text="-----OR-----")

        # Frame 2 Content (Lat Long)
        self.lat_in = CTkEntry(self.frame2, placeholder_text="Latitude")
        self.lng_in = CTkEntry(self.frame2, placeholder_text="Longitude")
        self.lng_in.grid(column=1, row=0)
        self.lat_in.grid(column=0, row=0)

        # Or 2
        self.or_text2 = CTkLabel(self.root, text="-----OR-----")

        # Place Entry
        self.place = CTkEntry(self.root, placeholder_text="Enter your city name")

        # Submit Button
        self.submit = CTkButton(self.root, text="Check Weather")

        # Pack all
        self.h_text.pack()
        self.frame1.pack()
        self.cond_text.pack()
        self.loc_button.pack()
        self.or_text1.pack()
        self.frame2.pack()
        self.or_text2.pack()
        self.place.pack()
        self.submit.pack()

    def run_window(self):
        self.root.mainloop()

app = WeatherApp()
app.run_window()
