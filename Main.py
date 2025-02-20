from Config import *
import cutie, subprocess, os, sys

from VideoGenerator import VideoGenerator




config = ConfigManager() 

video_generator = VideoGenerator()

def main():
    print("Starting ...")
    ShowMainMenu()
    


def ShowMainMenu():
    options = ["Generate Video", "Open Ressource Folder", "Quit !"]
    selected = options[cutie.select(options)]

    if selected == options[0]:
        #Fonction pour générer une video et l'envoyer
        print("Générer une vidéo")
        video_generator.generateVideo()
        
    elif selected == options[1]:
        subprocess.Popen(rf'explorer "{os.getcwd()}"')

    elif selected == options[2]:
        print("Bye bye !")
        quit()
    
    



if __name__ == "__main__":
    main()