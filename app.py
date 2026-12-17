def mp3_player():
    playlist = [
    {
        "file name": "Clair de Lune.mp3",
    },
    {
        "file name": "Chopin - Nocturne.mp3"
    },
    {
        "file name": "J.S. Bach - Prelude No. 1.mp3"
    }
]
    
    import pygame
    

    pygame.init()
    pygame.mixer.init()

    x=int(input("what song do you want to play: type number"))
    pygame.mixer.music.load(playlist[x]["file name"])
    pygame.mixer.music.play()
        # img=open("clair de lune.webp")
        # img.show()

    choice=(input("pause, unpause, or skip"))
    if choice == "pause":
        pygame.mixer.music.pause()
    if choice == "unpause" and pygame.mixer.music.pause():
        pygame.mixer.music.unpause()
    if choice == "skip":
        pygame.mixer.music.load(playlist[x+1]["file name"])
        pygame.mixer.music.play()
    


mp3_player()

  
    