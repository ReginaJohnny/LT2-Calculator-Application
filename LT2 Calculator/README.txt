Made by Regina Johnny
Images taken from the Lumber Tycoon 2 Fandom Wiki





###IMPORTANT###

This program is unsigned, which means that Windows or any other operating system will warn you/prevent you from
running the program.

On windows, if you get the "Windows protected your PC" popup, simply click the "More info" button right below
the paragraph, and it should allow you to run it. Alternatively if you have Steam, simply add it as a Steam
game and run it that way.





###How to use the program###

The program is very simple to use, but if you need help:

-Section 1 [Input]
X: Type the width of the plank
Y: Type the height of the plank
Z: Type the length of the plank
Count: Type how many planks you are calculating with these measurements

Preset MAX: Types the maximum allowed sizes in the X and Y fields for you (X 3 Y 2.4)
Preset 1x1: Types the measurements typically used for 1x1 planks (X 2 Y 1.8 Z 0.3)
Sticky: OFF by default, clicking it turns it ON and the window remains open if you click off

Calculate: Calculate plank prices based on the measurements you've given the program, results can be seen in section 3

-Section 2 [Addition]
This section is used for adding plank prices together. Press the green "+" buttons in section 3, and their prices will
get added together here. Press the red "C" button to clear the result.

-Section 3 [Tree list]
Trees and any custom trees you add will be listed here, along with their unit price, and their calcualted price (green number).
As mentioned in section 2, the green "+" button adds the price to section 2 for easy addition.

Drag the scrollbar or mousewheel to scroll up/down in the list. Note that mousewheel occasionally breaks, and I have no idea why,
or how to fix this.





###How to modify tree values/add custom trees###

Go to config.txt
Add and replace the following 4 lines:

name
price
image name (optional)
-

MAKE SURE TO PLACE THE LINES BEFORE THE "@" SYMBOL, it tells the program to stop reading the config.

Replace "name" with the name of the tree, "price" with the unit price, and "image name" with the name of the tree-
image in the Images folder. Note that adding an image is optional, you can delete the image line if you want to and
it will default to the test tree image.

It is IMPORTANT that you finish the template with the "-" symbol, as this is how the program knows to finish reading
and add the tree.





###Additional notes###

This program uses Python's round() function to calculate prices, which means it will round to the nearest whole number.
This may be inaccurate to the game by 1 lumberbuck.




