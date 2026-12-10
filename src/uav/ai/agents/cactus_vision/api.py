from cactus import Mirage

image = r'C:\Users\medvi\Downloads\ChatGPT Image Apr 6, 2025, 11_55_41 PM.png'
vision = Mirage()
output = vision.describe(image, options={"language": "en"})
print(output)