# Exercise 8.7 - Image Recognition
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to use a pretrained
# image recognition model in Python. AI explained how to load
# an image, pass it to an image classification model, and display
# the predicted labels and confidence scores.
# AI also helped me understand how external modules and pretrained
# AI models can be used for image recognition.
# I will test the program with different photos and review the results.

from transformers import pipeline
from PIL import Image

# AI explained that pipeline() can load a pretrained
# image classification model for image recognition.
classifier = pipeline(
    "image-classification",
    model="google/vit-base-patch16-224"
)

# AI helped me understand how to ask the user
# for the location of an image file.
image_path = input("Enter the image file path: ")

# AI explained that Image.open() loads the image
# so it can be processed by the model.
image = Image.open(image_path)

# AI explained that the model analyzes the image
# and returns possible labels with confidence scores.
results = classifier(image)

# AI helped me understand how to loop through
# the classification results and print them.
print("Image recognition results:")

for result in results[:5]:
    print(result["label"], "-", round(result["score"] * 100, 2), "%")