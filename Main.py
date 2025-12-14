from cmu_graphics import *
#Hello, Welcome to PizzaCustomization.AppTest!, Design your Pizza however you want, 
##Just be aware, some changes may be permament!
###Select Toppings before Size:)
app.TL = ["Pepperoni","Sausage","Olives","Pineapple"]
app.background = "black"
Label("PizzaCustomization.apptest",200,25,size=25,bold=True,fill="white")
app.CR = 75
PG=Group()
PC = Group(
    Circle(200,200,app.CR+16,fill="white"),
    Circle(200,200,app.CR,fill="burlyWood"))
Sauce = Circle(200,200,app.CR-10,fill="crimson")
Cheese= Circle(200,200,app.CR-16,fill="cornsilk")
PC.add(Sauce)
PC.add(Cheese)
PC.add(PG)
MB = Group()
S=Label("S",50,50,size=25,fill="white")
M=Label("M",150,50,size=25,fill="Red")
L=Label("L",250,50,size=25,fill="white")
XL=Label("XL",350,50,size=25,fill="white")
MB.add(S)
MB.add(M)
MB.add(L)
MB.add(XL)
SC=Group()
ST = Label("Sauce Type:",60,75,size=22,fill="red")
R=Label("Red",20,100,size=20,fill="red")
W=Label("White",70,100,size=20,fill="white")
SC.add(ST)
SC.add(R)
SC.add(W)
#Just for our lactose intolerant friends
Label("Cheese?",355,75,fill='gold',size=22)
Y=Label("Y",330,100,fill="Red",size=20)
N=Label("N",375,100,fill="White",size=20)
Clear=Label("CLEAR",200,340,fill="dodgerBlue",size=20)
def UPZ(nr):
    app.CR = nr
    for i, circle in enumerate(PC.children):
        if i == 0:
            circle.radius = app.CR + 16
        elif i == 1:
            circle.radius = app.CR
        elif i == 2:
            circle.radius = app.CR - 10
        elif i == 3:
            circle.radius = app.CR - 16
        
PL=Label("Pineapple",340,360,fill="Yellow",size=22)
OV=Group()
def drawPep(centerX,centerY,radius,fill="fireBrick"):
    Pep=Circle(centerX,centerY,radius,fill=fill)
    PG.add(Pep)
    return Pep
ASL=Label("Sausage",235,360,fill="sienna",size=22)
def drawO(centerX,centerY):
    OP1 = Circle(centerX,centerY,6,fill=None,border="black",borderWidth=3)
PepButton=Label("Pepperoni",60,360,fill="fireBrick",size=22)
OB = Label("Olives",150,360,fill="olive",size =22)
P1=Group(
    drawPep(230,200,10),
    drawPep(215,225.98,10),
    drawPep(185,225.98,10),
    drawPep(170,200,10),
    drawPep(185,174.02,10),
    drawPep(215,174.02,10),
    drawPep(200,200,10)
)
P2=Group(
    drawPep(200,260,10),
    drawPep(200,140,10),
    drawPep(260,200,10),
    drawPep(242.43,242.43,10),
    drawPep(242.43,157.57,10),
    drawPep(140,200,10),
    drawPep(157.57,157.57,10),
    drawPep(242.43,157.57,10),
    drawPep(157.57,242.43,10))
P3 = Group(
    drawPep(285,200,10),
    drawPep(273.61,242.50,10),
    drawPep(242.50,273.61,10),
    drawPep(157.5,273.612,10),
    drawPep(200,285,10),
    drawPep(126.39,242.50,10),
    drawPep(115,200,10),
    drawPep(273.612,157.5,10),
    drawPep(242.500,126.388,10),
    drawPep(126.38,157.500,10),
    drawPep(157.5,126.388,10),
    drawPep(200,115,10))
Saus=Group()
def drawSa(centerX,centerY):
    Sa=Circle(centerX,centerY,8,fill="rosyBrown")
    Saus.add(Sa)


PG.add(P1)
PG.add(P2)
PG.add(P3)
PG.visible = False
Bob = Group(
    Rect(0,0,400,400,fill="lightSlateGray"),
    Label("Wrong Choice, No Pizza for you!",200,200,size=20,fill="white"))
Bob.visible = False


def onMousePress(mouseX,mouseY):
    if S.hits(mouseX,mouseY):
        MB.fill = "white"
        S.fill = "red"
        UPZ(60)
        P2.visible = False
        P3.visible = False
    if M.hits(mouseX,mouseY):
        MB.fill = "white"
        M.fill = "red"
        UPZ(75)
        P2.visible = False
        P3.visible = False
    if L.hits(mouseX,mouseY):
        MB.fill = "white"
        L.fill = "red"
        UPZ(100)
        if P1.visible == True:
            P2.visible = True
        P3.visible = False
    if XL.hits(mouseX,mouseY):
        MB.fill = "white"
        XL.fill = "red"
        UPZ(115)
        if P1.visible == True:
            P2.visible = True
            P3.visible = True
    if R.hits(mouseX,mouseY):
        ST.fill = "Red"
        Sauce.fill = "Crimson"
    elif W.hits(mouseX,mouseY):
        ST.fill = "white"
        Sauce.fill = "ivory"
    if Y.hits(mouseX,mouseY):
        Y.fill = "red"
        N.fill="white"
        Cheese.opacity = 100
    if N.hits(mouseX,mouseY):
        N.fill = "red"
        Y.fill="white"
        Cheese.opacity = 0
    if PepButton.hits(mouseX,mouseY):
        P1.visible = True
        if "Pepperoni" in app.TL:
            app.TL.remove("Pepperoni")
        if "Pepperoni" != app.TL:
            PepButton.visible = False
    if ASL.visible == True:
        if ASL.hits(mouseX,mouseY) and ASL.fill == "sienna" and OB.fill == "olive" or OB.visible == False:
            ASL.fill ="grey"
        if ASL.fill == "grey" and Sauce.hits(mouseX,mouseY):
            ASL.fill="white"
        elif ASL.fill =="white" and Sauce.hits(mouseX,mouseY):
            drawSa(mouseX,mouseY)
            for Sa in Saus.children:
                Sa.toFront()
        if ASL.fill == "white" and ASL.hits(mouseX,mouseY):
            if "Sausage" in app.TL:
                app.TL.remove("Sausage")
            if "Sausage" != app.TL:
                ASL.visible = False
    if OB.visible == True:
        if OB.hits(mouseX,mouseY) and OB.fill == "olive" and ASL.fill == "sienna" or ASL.visible == False:
            OB.fill ="grey"
        if OB.fill == "grey" and Sauce.hits(mouseX,mouseY):
            drawO(mouseX,mouseY)
            OB.fill="white"
        elif OB.fill =="white" and Sauce.hits(mouseX,mouseY):
            drawO(mouseX,mouseY)
        if OB.fill == "white" and OB.hits(mouseX,mouseY):
            if "Olives" in app.TL:
                app.TL.remove("Olives")
            if "Olives" != app.TL:
                OB.visible = False
    if Clear.hits(mouseX,mouseY):
        PepButton.visible = True
        ASL.visible = True
        OB.visible = True
        if "Pepperoni" not in app.TL:
            app.TL.append("Pepperoni")
        if "Sausage" not in app.TL:
            app.TL.append("Sausage")
        if "Olives" not in app.TL:
            app.TL.append("Olives")
        Saus.clear()
        OV.clear()
        PG.visible = False
        ASL.fill = "sienna"
        OB.fill = "olive"
    if PL.hits(mouseX,mouseY):
        Bob.visible = True
cmu_graphics.run()
