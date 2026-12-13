# Exercise 8.3 - Creating Images with Pillow
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to create and draw an image
# using the Pillow module. AI explained how to create a new image,
# use RGB color values, create a drawing object, and draw shapes
# such as a triangle and a circle. AI also helped me understand
# how to position user-entered text on the image.
# I reviewed and tested the code to understand how it works.

from PIL import Image, ImageDraw

# AI explained that Image.new() creates a new image.
# The image size is set to 500 x 300 pixels with a purple background.
image = Image.new("RGB", (500, 300), (128, 0, 128))

# AI helped me understand that ImageDraw.Draw() allows
# us to draw shapes and text on the image.
draw = ImageDraw.Draw(image)

# AI explained how input() collects text from the user.
text = input("Enter some text: ")

# AI helped me understand how to draw a white triangle
# by defining its three corner coordinates.
draw.polygon([(175, 100), (325, 100), (250, 200)], fill=(255, 255, 255))

# AI explained how ellipse() can be used to draw a blue circle
# by specifying the bounding box coordinates.
draw.ellipse((215, 115, 285, 170), fill=(0, 0, 255))

# AI helped me understand how to use text() to place
# orange text near the lower-left corner of the image.
draw.text((40, 240), text, fill=(255, 165, 0))

# AI explained that show() opens the generated image
# so the user can view the result.
image.show()