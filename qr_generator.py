import qrcode as qr

img = qr.make("https://www.youtube.com/@gautamlifee")

img.save("youtube_qr.png")

print("QR Code Generated Successfully!")