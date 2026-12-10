import tkinter as tk
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os as os 
import sys as sys


oakprice,birchprice,cherryprice,elmprice,walnutprice,koaprice,firprice,palmprice,volcanoprice,snowglowprice,goldprice,zombieprice,cavecrawlerprice,frostprice,phantomprice,bluespruceprice,mapleprice,spookyprice,sinisterprice = 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19
custom1,custom2,custom3,custom4,custom5,custom6,custom7,custom8,custom9,custom10,custom11,custom12,custom13,custom14,custom15 = 20,21,22,23,24,25,26,27,28,29,30,31,32,33,34
oakpricebutton,birchpricebutton,cherrypricebutton,elmpricebutton,walnutpricebutton,koapricebutton,firpricebutton,palmpricebutton,volcanopricebutton,snowglowpricebutton,goldpricebutton,zombiepricebutton,cavecrawlerpricebutton,frostpricebutton,phantompricebutton,bluesprucepricebutton,maplepricebutton,spookypricebutton,sinisterpricebutton = 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
custom1button,custom2button,custom3button,custom4button,custom5button,custom6button,custom7button,custom8button,custom9button,custom10button,custom11button,custom12button,custom13button,custom14button,custom15button = 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
labelList = [oakprice,birchprice,cherryprice,elmprice,walnutprice,koaprice,firprice,palmprice,volcanoprice,snowglowprice,goldprice,zombieprice,cavecrawlerprice,frostprice,phantomprice,bluespruceprice,mapleprice,spookyprice,sinisterprice,custom1,custom2,custom3,custom4,custom5,custom6,custom7,custom8,custom9,custom10,custom11,custom12,custom13,custom14,custom15]
labelList2 = []
buttonlist = [oakpricebutton,birchpricebutton,cherrypricebutton,elmpricebutton,walnutpricebutton,koapricebutton,firpricebutton,palmpricebutton,volcanopricebutton,snowglowpricebutton,goldpricebutton,zombiepricebutton,cavecrawlerpricebutton,frostpricebutton,phantompricebutton,bluesprucepricebutton,maplepricebutton,spookypricebutton,sinisterpricebutton,custom1button,custom2button,custom3button,custom4button,custom5button,custom6button,custom7button,custom8button,custom9button,custom10button,custom11button,custom12button,custom13button,custom14button,custom15button] #do you believe that there is a better world out there?
#treeList =  ["oakprice","birchprice","cherryprice","elmprice","walnutprice","koaprice","firprice","palmprice","volcanoprice","snowglowprice","goldprice","zombieprice","cavecrawlerprice","frostprice","phantomprice","bluespruceprice","mapleprice","spookyprice","sinisterprice"]
treeList = []
#multList =  [10        ,15          ,10.5         ,6         ,11           ,26.4      ,18        ,32         ,38            ,10             ,36         ,30           ,35                ,86          ,420           ,40               ,16          ,54           ,90]
multList = []
optionSticky = False
global additionvalue
additionvalue = 0




def priceAdd(entry, price):
    entry.config(text = str(price) + "$")

def priceCalculate(unit, multiplier):

    try:
        result = round(unit * multiplier * int(countinput.get()))
    except ValueError:
        print("ValueError, either nothing is typed in one of the fields or there's something that isn't a number in there.")
    print(result)
    return result

def presetmax():
    xinput.delete(0, 999)
    xinput.insert(0, "3")

    yinput.delete(0, 999)
    yinput.insert(0, "2.4")

    zinput.delete(0, 999)
    zinput.insert(0, "")

def preset1x1():
    xinput.delete(0, 999)
    xinput.insert(0, "2")

    yinput.delete(0, 999)
    yinput.insert(0, "1.8")

    zinput.delete(0, 999)
    zinput.insert(0, "0.3")

def enableSticky():
    if root.attributes("-topmost") == False:
        root.attributes(topmost=True)
        stickyButton["style"] = "stickyON.TButton"
    else:
        root.attributes(topmost=False)
        stickyButton["style"] = "StickyOFF.TButton"



def addition(value):
    print("Running addition function")

    try:
        price = labelList.index(value)
        price = labelList2[price].cget("text")
        price = price.replace("$", "")
        price = int(price)

        global additionvalue
        additionvalue = additionvalue + price

        additionLabel.config(text=additionvalue)

        print(additionLabel.cget("text"))
    #except AttributeError:
    #    print("AttributeError")
    except IndexError:
        print("IndexError")


def additionclear():
    global additionvalue
    additionvalue = 0 #it's as shrimple as that
    additionLabel.config(text=additionvalue)


def runprogram():
    units = float(xinput.get()) * float(yinput.get()) * float(zinput.get())

    for i in labelList2:
        priceAdd(i, priceCalculate(units, multList[labelList2.index(i)]))
        print(i)




root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()

style = ttk.Style()
style.theme_use("clam")

style.configure("StickyOFF.TButton", background="#ff0000", foreground="black") 
style.configure("stickyON.TButton", background="#00FF0D", foreground="black") 
style.configure("calculateON.TButton", background="#0033FF", foreground="black")

style.configure("plusCALC.TButton", background="#027c00", foreground="white")
style.configure("clearCALC.TButton", background="#7B0000", foreground="white")

style.configure("treeNameDisplay.TLabel", font=("Sourcesans", 12))
style.configure("treePriceDisplay.TLabel", font=("Sourcesans", 12), foreground="#129700")
style.configure("clearLIST.TLabel")

#, background="#A1A1A1"

#Input field--------------------------------------------------------------------------------------------------------------------

ttk.Label(frm, text="X").grid(column=0, row=0)
xinput = ttk.Entry(frm)
xinput.grid(column=1, row=0)
ttk.Button(frm, text="Preset MAX", command=presetmax).grid(column=2, row=0)

ttk.Label(frm, text="Y").grid(column=0, row=1)
yinput = ttk.Entry(frm)
yinput.grid(column=1, row=1)
ttk.Button(frm, text="Preset 1x1", command=preset1x1).grid(column=2, row=1)

ttk.Label(frm, text="Z").grid(column=0, row=2)
zinput = ttk.Entry(frm)
zinput.grid(column=1, row=2)
stickyButton = ttk.Button(frm, text="Sticky", style="StickyOFF.TButton", command=enableSticky)
stickyButton.grid(column=2, row=2)

ttk.Label(frm, text="Count").grid(column=0, row=3)
countinput = ttk.Entry(frm)
countinput.grid(column=1, row=3)
countinput.insert(0,"1")
calculateButton = ttk.Button(frm, text="Calculate", style="calculateON.TButton", command=runprogram)
calculateButton.grid(column=2, row=3)

ttk.Label(frm, text="See README.txt for info").place(x=0, y=120)

additioncanvas = tk.Canvas(root, width=420, height=25, bg="#DDDBDB")
additioncanvas.grid(column=0, row=5)

additionButton = ttk.Button(additioncanvas, text="C", style="clearCALC.TButton", command=additionclear, width=2)
additionButton.place(x=2, y=0, anchor="nw") #??????
additionLabel = ttk.Label(additioncanvas, text="0")
additionLabel.place(x=40, y=5)


#Scrollable frame---------------------------------------------------------------------------------------------------------------

canvas = tk.Canvas(root, width=200, height=260)

scrollbar = ttk.Scrollbar(
    root,
    orient="vertical",
    command=canvas.yview
)


scrollable_frame = ttk.Frame(canvas, width=420, height=260)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)

def on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind("<Enter>", lambda event: canvas.bind_all("<MouseWheel>", on_mousewheel))
canvas.bind("<Leave>", lambda event: canvas.unbind_all("<MouseWheel>"))



canvas.configure(yscrollcommand=scrollbar.set)
canvas.configure(bg="#DDDBDB")

#Grid location for frame (DO NOT TOUCH IF YOU HAVE NO IDEA WHAT YOU'RE DOING)---------------------------------------------------
canvas.grid(row=6, column=0, sticky="nsew")
scrollbar.grid(row=6, column=1, sticky="ns")

root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)


#Tree list---------------------------------------------------------------------------------------------------------------------


#This part finds where the program is stored so it can easily access config.txt
if getattr(sys, 'frozen', False):
    calcpath = os.path.dirname(sys.executable)
else:
    calcpath = os.path.dirname(os.path.abspath(__file__))

configpath = os.path.join(calcpath, "config.txt")
imagepath = os.path.join(calcpath, "images\\")

config = open(configpath)
print(imagepath)
counter = 0
configTrees = True
for tree in labelList:


    stage = 1
    treename = "unknown"
    treeprice = 0
    theimage = os.path.join(imagepath, "THUMBtesttree.png") 


    for i in range(0, 4):
        line = config.readline()[:-1]

        #Check to see if the line isn't just one of these 3 symbols, as they are used to either stop or skip the process
        if line == "-":
            break
        elif line == "@" or line == "":
            configTrees = False
            break

        #Assign values to treename/price/image depending on stage
        if stage == 1:
            treename = line
            stage = 2
        elif stage == 2:
            treeprice = float(line)
            stage = 3
        elif stage == 3:
            theimage = os.path.join(imagepath, line)
            stage = 1


    if configTrees == False:
        break


    if treename == "unknown" or treeprice == 0:
        pass
    else:
        #print(tree)
        #Adds the green + button on the interface
        buttonlist[counter] = ttk.Button(scrollable_frame, text="+", command=lambda x=tree: addition(x), width=2, style = "plusCALC.TButton").grid(column=0, row=counter)

        #Adds the tree image to the interface
        image = Image.open(theimage)
        image = image.resize((40, 40))
        treeimage = ImageTk.PhotoImage(image)
        label = ttk.Label(scrollable_frame, image = treeimage)
        label.image = treeimage
        label.grid(column=1, row=counter)

        #Append treename to treelist for identification, then add it to the interface
        treeList.append(treename)
        label = ttk.Label(scrollable_frame, text = treeList[counter], style = "treeNameDisplay.TLabel").grid(column=2, row=counter)

        #Append treeprice to multlist for calculation, then add it to the interface
        multList.append(int(treeprice))
        label = ttk.Label(scrollable_frame, text = multList[counter], style = "treeNameDisplay.TLabel").grid(column=3, row=counter)

        #Add calculated price label to the interface with unique ID so the value can be changed
        tree = ttk.Label(scrollable_frame, text = "0$", style = "treePriceDisplay.TLabel")
        tree.grid(column=4, row=counter)
        labelList2.append(tree)
        counter = counter + 1




        
config.close()





root.title("LT2 Calculator")
root.iconbitmap(os.path.join(imagepath, "icon.ico"))

root.minsize(270, 450)
root.maxsize(400, 450)
root.geometry("270x450")

root.configure(bg="#DDDBDB")

root.mainloop()