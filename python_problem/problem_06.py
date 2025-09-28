#Write a function named "isLandscape" that takes 2 numbers (image width and height) as arguments and the function
# returns Landscape if the image width has a higher value than height. Returns Portrait otherwise

def isLandscape(width,height):
    if width>height:
        return "Landscape"
    else:
        return "Portrait"

print(isLandscape(600,500))