def mp3_player():
    playlist = [
    {
        "file name": "Clair de Lune.mp3",
    },
    {
        "name": "Song2"
    },
    {
        "name": "Song3"
    }
]
    
    import pygame
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load(playlist[0]["file name"])
    pygame.mixer.music.play()
mp3_player()

  
    