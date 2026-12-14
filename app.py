def mp3_player():
    playlist = [
    {
        "name": "Clair de Lune",
    },
    {
        "name": "Song2"
    },
    {
        "name": "Song3"
    }
]

    import pygame
    pygame.mixer.music.load("Clair de Lune.mp3")
    pygame.mixer.music.play("Clair de Lune.mp3")

mp3_player()

  
    