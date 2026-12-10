from cactus import Mirage


image = r''
vision = Mirage()
output = vision.describe(image, options={"language": "en"})
print(output)
