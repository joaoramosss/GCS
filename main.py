import qrcode as qr

print("Hello World")

img = qr.make("HELLO WORLD")
img.save("qrcode.png")

# teste