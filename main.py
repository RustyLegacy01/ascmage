from PIL import Image
import numpy as np

CHARLIST = ("@", "#", "%", "?", "!", "*", "=", "+", "~", "-", ";", ":", ",", "'", "`", ".", " ")
CROP_SIZE = 32

image = Image.open("images/obama.jpg").convert("L")

def averageColour(cell):
	# Convert image to NumPy array and calculate mean per channel
	npImg = np.array(cell)
	avgImg = npImg.mean()
	return avgImg

def printImg(printList: list[str]) -> None:
	for row in range(0, len(printList)-1):
		outString = ""

		for char in printList[row]:
			outString += char
		
		print(outString)	

cols = image.width // CROP_SIZE
rows = image.height // CROP_SIZE

asciiImg = [[" " for _ in range(cols)] for _ in range(rows)]

for row in range(0, cols-1):
	for col in range(0, rows-1):
			left = col * CROP_SIZE
			upper = row * CROP_SIZE
			right = left + CROP_SIZE
			lower = upper + CROP_SIZE

			cell = image.crop((left, upper, right, lower))

			avgColour = averageColour(cell)

			# Now find which ASCII character corresponds to it.
			charIndex = int(avgColour / 255 * (len(CHARLIST) - 1))
			char = CHARLIST[charIndex]

			asciiImg[row].append(char)

printImg(asciiImg)
			
