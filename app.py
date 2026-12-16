def mp3_player():
    playlist = [
    {
        "file name": "Clair de Lune.mp3",
    },
    {
        "file name": "Chopin - Nocturne.mp3"
    },
    {
        "file name": "Beethoven - Moonlight Sonata.mp3"
    }
]
    
    import pygame
    import 

    pygame.init()
    pygame.mixer.init()

    x=int(input("what song do you want to play: type number"))
    if pygame.mixer.music.load(playlist[x]["file name"]):
        pygame.mixer.music.play()
        img=open("clair de lune.webp")
        img.show()

        choice=input("do you want to pause the song?")
    if pause == "yes":
        pygame.mixer.music.pause()
    


mp3_player()

  
    