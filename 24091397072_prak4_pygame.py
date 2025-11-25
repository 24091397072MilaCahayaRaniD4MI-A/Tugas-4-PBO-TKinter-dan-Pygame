import pygame
import sys

# Inisialisasi pygame
pygame.init()
pygame.mixer.init()     #suara

# Tambahkan suara 
pygame.mixer.music.load("Blue Moon.mp3")
pygame.mixer.music.play(-1)     # -1 = looping terus

image = pygame.image.load("logo_unesa.png")

# Ukuran jendela
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Menampilkan Gambar + Background")

# Ubah ukuran gambar (Opsional)
image = pygame.transform.scale(image, (300, 150))

# Posisi gambar ditengah
x = (width // 2) - (image.get_width() // 2)
y = (height // 2) - (image.get_height() // 2)

# Main Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((255, 255, 255))    # background putih 
    screen.blit(image, (x, y))      # tampilkan gambar
    pygame.display.update()
