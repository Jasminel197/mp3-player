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
    keep_playing = "yes"

    pygame.init()
    pygame.mixer.init()
    
    x=int(input("what song do you want to play: type number"))
    pygame.mixer.music.load(playlist[x]["file name"])
    pygame.mixer.music.play()
    # img=open("clair de lune.webp")
    # img.show()
    
    while keep_playing == "yes":
        
        choice=(input("pause, unpause, or skip"))
        if choice == "pause":
            pygame.mixer.music.pause()
        if choice == "unpause":
            pygame.mixer.music.unpause()
        if choice == "skip":
            try: 
                pygame.mixer.music.load(playlist[x+1]["file name"])
                pygame.mixer.music.play()
            except KeyError:
                pygame.mixer.music.load(playlist[0]["filename"])
                pygame.mixer.music.play()


mp3_player()


window = tk.Tk()
window.geometry("300x200")

tk.Label(window, text="Top", bg="lightblue").pack(fill="x")
tk.Label(window, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(window, text="Bottom", bg="lightpink").pack(fill="x")

window.mainloop()
