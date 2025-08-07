import random

Playlist = ['Die with a smile', 'Sweet Dreams', 'Happy', 'Lo que ayer fue', 'Me aferro a Ti', 'Queremos fuego']

reproduccion = list(Playlist)

random.shuffle(reproduccion)

print("Playlist")
for cancion in Playlist:
    print(f"-{cancion}")

print("Se esta reproduciendo: ")
for cancion in reproduccion:
    print(f"-{cancion}")