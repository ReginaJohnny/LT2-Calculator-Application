import tkinter as tk
from tkinter import *
from tkinter import ttk





treeList =  ["oakprice","birchprice","cherryprice","elmprice","walnutprice","koaprice","firprice","palmprice","volcanoprice","snowglowprice","goldprice","zombieprice","cavecrawlerprice","frostprice","phantomprice","bluespruceprice","mapleprice","spookyprice","sinisterprice"]
multList =  [10        ,15          ,10.5         ,6         ,11           ,26.4      ,18        ,32         ,38            ,10             ,36         ,30           ,35                ,86          ,420           ,40               ,16          ,54           ,90]
optionSticky = False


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




def runprogram():
    labelList = [oakprice,birchprice,cherryprice,elmprice,walnutprice,koaprice,firprice,palmprice,volcanoprice,snowglowprice,goldprice,zombieprice,cavecrawlerprice,frostprice,phantomprice,bluespruceprice,mapleprice,spookyprice,sinisterprice]

    units = float(xinput.get()) * float(yinput.get()) * float(zinput.get())

    for i in labelList:
        priceAdd(i, priceCalculate(units, multList[labelList.index(i)]))
        print(i)




root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()

style = ttk.Style()
style.theme_use("winnative")
style.configure("StickyOFF.TButton", background="#ff0000", foreground="black") 
style.configure("stickyON.TButton", background="#00FF0D", foreground="black") 

style.configure("calculateON.TButton", background="#0033FF", foreground="black")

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


#Scrollable frame---------------------------------------------------------------------------------------------------------------

canvas = tk.Canvas(root, width=200, height=100)

scrollbar = ttk.Scrollbar(
    root,
    orient="vertical",
    command=canvas.yview
)


scrollable_frame = ttk.Frame(canvas, width=200, height=100)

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

#Grid location for frame (DO NOT TOUCH IF YOU HAVE NO IDEA WHAT YOU'RE DOING)---------------------------------------------------
canvas.grid(row=4, column=0, sticky="nsew")
scrollbar.grid(row=4, column=1, sticky="ns")

root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)


#Tree list---------------------------------------------------------------------------------------------------------------------
kk = 0
for tree in treeList:
    label = ttk.Label(scrollable_frame, text = tree[:-5]).grid(column=0, row=kk)
    kk += 1

oakprice = ttk.Label(scrollable_frame, text = "0$")
oakprice.grid(column=1, row=0)

birchprice = ttk.Label(scrollable_frame, text = "0$")
birchprice.grid(column=1, row=1)

cherryprice = ttk.Label(scrollable_frame, text = "0$")
cherryprice.grid(column=1, row=2)

elmprice = ttk.Label(scrollable_frame, text = "0$")
elmprice.grid(column=1, row=3)

walnutprice = ttk.Label(scrollable_frame, text = "0$")
walnutprice.grid(column=1, row=4)

koaprice = ttk.Label(scrollable_frame, text = "0$")
koaprice.grid(column=1, row=5)

firprice = ttk.Label(scrollable_frame, text = "0$")
firprice.grid(column=1, row=6)

palmprice = ttk.Label(scrollable_frame, text = "0$")
palmprice.grid(column=1, row=7)

volcanoprice = ttk.Label(scrollable_frame, text = "0$")
volcanoprice.grid(column=1, row=8)

snowglowprice = ttk.Label(scrollable_frame, text = "0$")
snowglowprice.grid(column=1, row=9)

goldprice = ttk.Label(scrollable_frame, text = "0$")
goldprice.grid(column=1, row=10)

zombieprice = ttk.Label(scrollable_frame, text = "0$")
zombieprice.grid(column=1, row=11)

cavecrawlerprice = ttk.Label(scrollable_frame, text = "0$")
cavecrawlerprice.grid(column=1, row=12)

frostprice = ttk.Label(scrollable_frame, text = "0$")
frostprice.grid(column=1, row=13)

phantomprice = ttk.Label(scrollable_frame, text = "0$")
phantomprice.grid(column=1, row=14)

bluespruceprice = ttk.Label(scrollable_frame, text = "0$")
bluespruceprice.grid(column=1, row=15)

mapleprice = ttk.Label(scrollable_frame, text = "0$")
mapleprice.grid(column=1, row=16)

spookyprice = ttk.Label(scrollable_frame, text = "0$")
spookyprice.grid(column=1, row=17)

sinisterprice = ttk.Label(scrollable_frame, text = "0$")
sinisterprice.grid(column=1, row=18)





root.title("LT2 Calculator LITE")
root.minsize(270, 240)
root.maxsize(270, 240)
root.mainloop()