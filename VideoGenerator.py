# -*- coding: utf-8 -*-


from Config import ConfigManager
import random, json, os, sys, datetime
from moviepy import *

from pathlib import Path

config = ConfigManager()

HERE = Path(__file__).parent

backgrounds_path = HERE / config.getParam("folders.background_video")




class VideoGenerator:

    background_path = ""
    quotes_files = ""

    def __init__(self):
        self.background_path = config.getParam("folders.background_video")
        self.quotes_files = config.getParam("files.preset_file")

    def getRandomQuote(self):
        with open(self.quotes_files, "r", encoding="utf-8") as file:
            quotes = json.loads(file.read())["motivational_quotes"]
            
            quote = quotes[random.randint(0, len(quotes)-1)]

            file.close()
        return quote
    
    def generateVideo(self):

        random_background_path = list(backgrounds_path.rglob("*.mp4"))

        background_clip = VideoFileClip(random_background_path)

        # Reduce the audio volume to 80% of his original volume
        background_clip = background_clip.with_volume_scaled(0.2)

        # Generate a text clip. You can customize the font, color, etc.
        txt_clip = TextClip(
            font=config.getParam("files.text_font").encode('utf-8'),
            text=self.getRandomQuote(),
            font_size=25, 
            color="white",
            method="caption",
            size=(400, 200),
            text_align="center"
        )

        # Say that you want it to appear for 10s at the center of the screen
        txt_clip = txt_clip.with_position("center").with_duration(background_clip.duration)
        

        # Overlay the text clip on the first video clip
        video = CompositeVideoClip([background_clip, txt_clip])

        # Write the result to a file (many options available!)
        video.write_videofile(os.getcwd() + config.getParam("folders.generated_video") + "result.mp4")

print(list(backgrounds_path.rglob("*.mp4")))
