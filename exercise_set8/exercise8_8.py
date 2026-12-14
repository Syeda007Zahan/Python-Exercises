# Exercise 8.8 - Batch Convert JPG Images to Black and White
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to process multiple image
# files in a folder using Python. AI explained how to use os.listdir()
# to retrieve filenames, how to check file extensions, and how to
# use Pillow to open and convert images to grayscale.
# AI also helped me understand how to create a separate output folder
# and save the converted images without modifying the originals.
# I reviewed and tested the code to understand its functionality.

import os
from PIL import Image

# AI explained that input() can be used to get the source folder
# containing the JPG images from the user.
input_folder = input("Enter the folder path containing JPG images: ")

# AI helped me understand that a separate output folder
# protects the original images from being modified.
output_folder = input("Enter the folder path for black and white images: ")

# AI explained that os.makedirs() creates a folder
# if it does not already exist.
os.makedirs(output_folder, exist_ok=True)

# AI explained that os.listdir() returns the filenames
# available inside the source folder.
for filename in os.listdir(input_folder):

    # AI helped me understand how to check whether
    # a filename ends with the JPG extension.
    if filename.lower().endswith(".jpg"):

        # AI explained how os.path.join() combines
        # a folder path and a filename.
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        # AI explained that Image.open() loads the image
        # and convert("L") changes it to grayscale.
        image = Image.open(input_path)
        black_white_image = image.convert("L")

        # AI helped me understand how save() stores
        # the converted image in the destination folder.
        black_white_image.save(output_path)

        print(f"Converted: {filename}")

# AI explained how a final message can inform the user
# that the batch conversion process has finished.
print("All JPG images have been converted to black and white!")