from PIL import Image

W = 512
H = 512

col1 =	(185,213,188)
col2 =	(144,184,155)

img = Image.new("RGB", (W, H),  (0, 0, 0))

for y in range(H):
    for x in range(W):
        if y < H/2:
            if x < W/2:
                img.putpixel((x, y), col1)
            else:
                img.putpixel((x, y), col2)
        else:
            if x >= W/2:
                img.putpixel((x, y), col1)
            else:
                img.putpixel((x, y), col2)

img.save("grid.png")
