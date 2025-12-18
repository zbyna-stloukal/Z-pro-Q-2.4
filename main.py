import tkinter as tk
from tkinter import *
import math
from fractions import Fraction
from cmath import cos, sin
from math import tan,cos, acos
import math as m
from unittest import result
from tkinter import messagebox,Tk
from tkinter import filedialog
from tkinter.filedialog import asksaveasfile
from tkinter import END


x1=(float(0))
y1=(float(0))
z1=(float(0))

x2=(float(0))
y2=(float(0))
z2=(float(0))


x3=(float(0))
y3=(float(0))
z3=(float(0))

x4=(float(0))
y4=(float(0))
z4=(float(0))

x5=(float(0))
y5=(float(0))
z5=(float(0))

x6=(float(0))
y6=(float(0))
z6=(float(0))

x7=(float(0))
y7=(float(0))
z7=(float(0))

x8=(float(0))
y8=(float(0))
z8=(float(0))

x9=(float(0))
y9=(float(0))
z9=(float(0))

x10=(float(0))
y10=(float(0))
z10=(float(0))

x11=(float(0))
y11=(float(0))
z11=(float(0))

x12=(float(0))
y12=(float(0))
z12=(float(0))
uhly=0



okno=tk.Tk ()
okno.title("Převodník X Y Z na L R A")
okno.geometry("900x800+300+100")
okno.resizable(False,False)
okno.configure(bg="blue")
#okno.iconbitmap("ikona.ico ")
#logo = ImageTk.PhotoImage(Image.open("logo.jpg").resize((685,300)))


def aaa():
    def new():
        def home_page():
            home_frame=tk.Frame(main_frame)
            def prvni_vstup():
                global n
                global radius
                n=nv.get()
                if n=="":
                    messagebox.showerror("chyba","Napiš počet rovných částí(délek)")
                elif n<"11":
                    messagebox.showerror("maximalně jedenact")    
                elif n==(not float) :
                    messagebox.showerror("pico","zadej cislo")    
                n=n.replace(",",".")
                n=int(n)
                
                radius=rv.get()
                if radius=="":
                    messagebox.showerror("chyba","Zadej rádius")
                radius=radius.replace(",",".")
                radius=int(radius)
                #nv.delete(0,END)
                #rv.delete(0,END)
                indikate(menu_indicator,menu_page)
                

            lb=tk.Label(home_frame,text="\n",font=("Bold",30))
            lb.grid(row=0,column=1)
            home_frame.pack(pady=20)
            
            nv=Entry(home_frame)
            nv.grid(row=1,column=1, padx=10,pady=10)
            nv.configure(width=10,font=("40",15))
            nv.focus()
            nv.get()

            rv=Entry(home_frame)
            rv.grid(row=2,column=1, padx=10,pady=10)
            rv.configure(width=10,font=("40",15))
            rv.get()

            lnv=Label(home_frame,text="Počet délek")
            lnv.configure(width=10, height=1,font=("40",20))
            lnv.grid(row=1,column=0, padx=10,pady=10)

            lrv=Label(home_frame,text="Rádius")
            lrv.configure(width=10, height=1,font=("40",20))
            lrv.grid(row=2,column=0 ,padx=10,pady=10)

            tlacitko2=Button(home_frame,width=15, text="vlož",command=prvni_vstup)
            tlacitko2.grid(row=3,column=1, padx=10,pady=10)
            tlacitko2.configure(width=9,height=1,font=("40",15))

            

        def menu_page():
            menu_frame=tk.Frame(main_frame)
            
            lb=tk.Label(menu_frame,text="X Y Z",font=("Bold",30))
            lb.grid(row=0,column=0)
            menu_frame.pack(pady=20)
            
            def pocitej():
                def vst_jedna():
                    global x1,y1,z1
                    x1=xx1.get()
                    if x1=="":
                        x1=str(0)
                    x1=x1.replace(",",".") 
                    x1=float(x1)
                    y1=yy1.get()
                    if y1=="":
                        y1=str(0)
                    y1=y1.replace(",",".")
                    y1=float(y1)
                    z1=zz1.get()
                    if z1=="":
                        z1=str(0)
                    z1=z1.replace(",",".")
                    z1=float(z1)
                def vst_dva():
                    global x2,y2,z2
                    x2=xx2.get()
                    if x2=="":
                        x2=str(0) 
                    x2=x2.replace(",",".")
                    x2=float(x2)
                    y2=yy2.get()
                    if y2=="":
                        y2=str(0)
                    y2=y2.replace(",",".")
                    y2=float(y2)
                    z2=zz2.get()
                    if z2=="":
                        z2=str(0)
                    z2=z2.replace(",",".")
                    z2=float(z2)
                def vst_tri():
                    global x3,y3,z3
                    x3=xx3.get() 
                    if x3=="":
                        x3=str(0)
                    x3=x3.replace(",",".")
                    x3=float(x3)
                    y3=yy3.get()
                    if y3=="":
                        y3=str(0)
                    y3=y3.replace(",",".")
                    y3=float(y3)
                    z3=zz3.get()
                    if z3=="":
                        z3=str(0)
                    z3=z3.replace(",",".")
                    z3=float(z3)
                def vst_ctyry():
                    global x4,y4,z4
                    x4=xx4.get()
                    if x4=="":
                        x4=str(0)
                    x4=x4.replace(",",".")
                    x4=float(x4)
                    y4=yy4.get()
                    if y4=="":
                        y4=str(0)
                    y4=y4.replace(",",".")
                    y4=float(y4)
                    z4=zz4.get()
                    if z4=="":
                        z4=str(0)
                    z4=z4.replace(",",".")
                    z4=float(z4)
                def vst_pet():
                    global x5,y5,z5
                    x5=xx5.get()
                    if x5=="":
                        x5=str(0)
                    x5=x5.replace(",",".")
                    x5=float(x5)
                    y5=yy5.get()
                    if y5=="":
                        y5=str(0)
                    y5=y5.replace(",",".")
                    y5=float(y5)
                    z5=zz5.get()
                    if z5=="":
                        z5=str(0)
                    z5=z5.replace(",",".")
                    z5=float(z5)
                def vst_sest():
                    global x6,y6,z6
                    x6=xx6.get()
                    if x6=="":
                        x6=str(0)
                    x6=x6.replace(",",".")
                    x6=float(x6)        
                    y6=yy6.get()
                    if y6=="":
                        y6=str(0)
                    y6=y6.replace(",",".")
                    y6=float(y6)
                    z6=zz6.get()
                    if z6=="":
                        z6=str(0)
                    z6=z6.replace(",",".")
                    z6=float(z6)

                def vst_sedum():
                    global x7,y7,z7
                    x7=xx7.get()
                    if x7=="":
                        x7=str(0)
                    x7=x7.replace(",",".")
                    x7=float(x7)        
                    y7=yy7.get()
                    if y7=="":
                        y7=str(0)
                    y7=y7.replace(",",".")
                    y7=float(y7)
                    z7=zz7.get()
                    if z7=="":
                        z7=str(0)
                    z7=z7.replace(",",".")
                    z7=float(z7)   

                def vst_osum():
                    global x8,y8,z8
                    x8=xx8.get()
                    if x8=="":
                        x8=str(0)
                    x8=x8.replace(",",".")
                    x8=float(x8)        
                    y8=yy8.get()
                    if y8=="":
                        y8=str(0)
                    y8=y8.replace(",",".")
                    y8=float(y8)
                    z8=zz8.get()
                    if z8=="":
                        z8=str(0)
                    z8=z8.replace(",",".")
                    z8=float(z8)  

                def vst_devet():
                    global x9,y9,z9
                    x9=xx9.get()
                    if x9=="":
                        x9=str(0)
                    x9=x9.replace(",",".")
                    x9=float(x9)        
                    y9=yy9.get()
                    if y9=="":
                        y9=str(0)
                    y9=y9.replace(",",".")
                    y9=float(y9)
                    z9=zz9.get()
                    if z9=="":
                        z9=str(0)
                    z9=z9.replace(",",".")
                    z9=float(z9)

                def vst_deset():
                    global x10,y10,z10
                    x10=xx10.get()
                    if x10=="":
                        x10=str(0)
                    x10=x10.replace(",",".")
                    x10=float(x10)        
                    y10=yy10.get()
                    if y10=="":
                        y10=str(0)
                    y10=y10.replace(",",".")
                    y10=float(y10)
                    z10=zz10.get()
                    if z10=="":
                        z10=str(0)
                    z10=z10.replace(",",".")
                    z10=float(z10)
                def vst_jedenact():
                    global x11,y11,z11
                    x11=xx11.get()
                    if x11=="":
                        x11=str(0)
                    x11=x11.replace(",",".")
                    x11=float(x11)        
                    y11=yy11.get()
                    if y11=="":
                        y11=str(0)
                    y11=y11.replace(",",".")
                    y11=float(y11)
                    z11=zz11.get()
                    if z11=="":
                        z11=str(0)
                    z11=z11.replace(",",".")
                    z11=float(z11)
                def vst_dvanact():
                    global x12,y12,z12
                    x12=xx12.get()
                    if x12=="":
                        x12=str(0)
                    x12=x12.replace(",",".")
                    x12=float(x12)        
                    y12=yy12.get()
                    if y12=="":
                        y12=str(0)
                    y12=y12.replace(",",".")
                    y12=float(y12)
                    z12=zz12.get()
                    if z12=="":
                        z12=str(0)
                    z12=z12.replace(",",".")
                    z12=float(z12)

                if n==1:
                    vst_jedna(),vst_dva()
                elif n==2:
                    vst_jedna(),vst_dva(),vst_tri()
                elif n==3:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry()
                elif n==4:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet()
                elif n==5:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet(),vst_sest()
                elif n==6:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet(),vst_sest(),vst_sedum()
                elif n==7:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet(),vst_sest(),vst_sedum(),vst_osum()
                elif n==8:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet(),vst_sest(),vst_sedum(),vst_osum(),vst_devet()
                elif n==9:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet(),vst_sest(),vst_sedum(),vst_osum(),vst_devet(),vst_deset()
                elif n==10:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet(),vst_sest(),vst_sedum(),vst_osum(),vst_devet(),vst_deset(),vst_jedenact()
                elif n==11:
                    vst_jedna(),vst_dva(),vst_tri(),vst_ctyry(),vst_pet(),vst_sest(),vst_sedum(),vst_osum(),vst_devet(),vst_deset(),vst_jedenact(),vst_dvanact()

                global koordinaty
                koordinaty = [[x1,y1,z1],[x2,y2,z2],[x3,y3,z3],[x4,y4,z4],[x5,y5,z5],[x6,y6,z6],[x7,y7,z7],[x8,y8,z8],[x9,y9,z9],[x10,y10,z10],[x11,y11,z11],[x12,y12,z12]]

                v1x=x2-x1
                v1y=y2-y1
                v1z=z2-z1
                v1=[v1x,v1y,v1z]

                v2x=x3-x2
                v2y=y3-y2
                v2z=z3-z2
                v2=[v2x,v2y,v2z]

                v3x=x4-x3
                v3y=y4-y3
                v3z=z4-z3
                v3=[v3x,v3y,v3z]

                v4x=x5-x4
                v4y=y5-y4
                v4z=z5-z4
                v4=[v4x,v4y,v4z]

                v5x=x6-x5
                v5y=y6-y5
                v5z=z6-z5
                v5=[v5x,v5y,v5z]

                v6x=x7-x6
                v6y=y7-y6
                v6z=z7-z6
                v6=[v6x,v6y,v6z]

                v7x=x8-x7
                v7y=y8-y7
                v7z=z8-z7
                v7=[v7x,v7y,v7z]

                v8x=x9-x8
                v8y=y9-y8
                v8z=z9-z8
                v8=[v8x,v8y,v8z]

                v9x=x10-x9
                v9y=y10-y9
                v9z=z10-z9
                v9=[v9x,v9y,v9z]

                v10x=x11-x10
                v10y=y11-y10
                v10z=z11-z10
                v10=[v10x,v10y,v10z]

                v11x=x12-x11
                v11y=y12-y11
                v11z=z12-z11
                v11=[v11x,v11y,v11z]
                #zakladni vektory a na delky
                vektory=[v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11]
                       #ddelky
                delky=[]
                for ve in vektory:
                    [a,b,c]=ve
                    delka=((a)**2+(b)**2+(c)**2)**(1/2)
                    delky.append(delka)
                
                # dvojite vektry na uhly
                uv1=v1+v2
                uv2=v2+v3
                uv3=v3+v4
                uv4=v4+v5
                uv5=v5+v6
                uv6=v6+v7
                uv7=v7+v8
                uv8=v8+v9
                uv9=v9+v10
                uv10=v10+v11
                uve=[uv1,uv2,uv3,uv4,uv5,uv6,uv7,uv8,uv9,uv10]
                
                #uhly
                global uhly
                uhly=[]
                for uhe in uve[:n-1]:
                    [a,b,c,a1,b1,c1]=uhe          
                    uhelz=(a*a1+b*b1+c*c1)/(((a)**2+(b)**2+(c)**2)**(1/2)*((a1)**2+(b1)**2+(c1)**2)**(1/2))        
                    uhel=(m.degrees(math.acos(uhelz)))
                    uhel=round(uhel,2)
                    uhly.append(uhel)
                while (len(uhly))<(len(delky)):
                    uhly.append(0)
                    if (len(uhly))==(len(delky)):
                        break
                
                odpocet=[]
                for i in uhly[:n-1]:
                    uhelx1=180-i
                    uhel1napul=uhelx1/2
                    odpoc1=(math.tan(math.radians(uhel1napul)))**-1  # tan na -1 je kotangens
                    odp1=radius*odpoc1
                    odpocet.append(odp1)
                while (len(odpocet)) < (len(delky)):
                    odpocet.append(0)
                    if (len(odpocet))==(len(delky)):
                        break
                    odpocet
            
                global delkyh        #[]=delkyh
                delka1=delky[0]-odpocet[0]
                delka2=delky[1]-odpocet[0]-odpocet[1]
                delka3=delky[2]-odpocet[1]-odpocet[2]
                delka4=delky[3]-odpocet[2]-odpocet[3]
                delka5=delky[4]-odpocet[3]-odpocet[4]
                delka6=delky[5]-odpocet[4]-odpocet[5]
                delka7=delky[6]-odpocet[5]-odpocet[6]
                delka8=delky[7]-odpocet[6]-odpocet[7]
                delka9=delky[8]-odpocet[7]-odpocet[8]
                delka10=delky[9]-odpocet[8]-odpocet[9]
                delka11=delky[10]-odpocet[9]-odpocet[10]
                delka1=round(delka1,2)
                delka2=round(delka2,2)
                delka3=round(delka3,2)
                delka4=round(delka4,2)
                delka5=round(delka5,2)
                delka6=round(delka6,2)
                delka7=round(delka7,2)
                delka8=round(delka8,2)
                delka9=round(delka9,2)
                delka10=round(delka10,2)
                delka11=round(delka11,2)
                delkyh=[delka1,delka2,delka3,delka4,delka5,delka6,delka7,delka8,delka9,delka10,delka11]
                #trojite vektory na rotace
                rv1=v1+v2+v3
                rv2=v2+v3+v4
                rv3=v3+v4+v5
                rv4=v4+v5+v6
                rv5=v5+v6+v7
                rv6=v6+v7+v8
                rv7=v7+v8+v9
                rv8=v8+v9+v10
                rv9=v9+v10+v11
                rve=[rv1,rv2,rv3,rv4,rv5,rv6,rv7,rv8,rv9]
                global rotaceh
                rotaceh=[]
                #rotace 
                for i in rve[:n-1]:
                    [a1,b1,c1,a2,b2,c2,a3,b3,c3]=i
                    cos1=(a1*a2+b1*b2+c1*c2)/(((a1)**2+(b1)**2+(c1)**2)**(1/2)*((a2)**2+(b2)**2+(c2)**2)**(1/2))
                    cos2=(a2*a3+b2*b3+c2*c3)/(((a2)**2+(b2)**2+(c2)**2)**(1/2)*((a3)**2+(b3)**2+(c3)**2)**(1/2))
                    rd1=((a1)**2+(b1)**2+(c1)**2)**(1/2)
                    rd2=((a2)**2+(b2)**2+(c2)**2)**(1/2)
                    rd3=((a3)**2+(b3)**2+(c3)**2)**(1/2)
                    copr1=cos1*rd1
                    prod1=(copr1/rd2)
                    v1xx=a2*prod1
                    v1yy=b2*prod1
                    v1zz=c2*prod1
                    v1xh=v1xx-a1
                    v1yh=v1yy-b1
                    v1zh=v1zz-c1
                    pr1h=[v1xh,v1yh,v1zh]
                    copr2=(cos2*rd3)
                    prod2=(copr2/rd2)
                    v2xx=a2*prod2
                    v2yy=b2*prod2
                    v2zz=c2*prod2
                    v2xh=v2xx-a3
                    v2yh=v2yy-b3
                    v2zh=v2zz-c3
                    pr2h=[v2xh,v2yh,v2zh]
                    rotu=pr1h+pr2h
                    [a,b,c,a1,b1,c1]=rotu          
                    rot=(a*a1+b*b1+c*c1)/(((a)**2+(b)**2+(c)**2)**(1/2)*((a1)**2+(b1)**2+(c1)**2)**(1/2))  
                    rotacen=(m.degrees(math.acos(rot)))
                    rotacen=round(rotacen,2)
                   
                    

                    rotaceh.append(rotacen)
                rotaceh.insert(0,"0")  
                # Délka trubky
                pi = 3.14159265359
                deluh=[]

                for u in uhly[:n-1]:
                    obvod = (2*pi) * radius
                    kus = obvod/360
                    kus_obvodu = kus * u
                    deluh.append(kus_obvodu)
                deluh = sum(deluh)
                global delka_trubky 
                souc_del = sum(delkyh[:n])
                delka_trubky = souc_del + deluh
                delka_trubky = round(delka_trubky,2)
                
                  
                global vse
                vse=[]
                vse=[delkyh[:n],rotaceh[:n-1],uhly[:n-1]] 
                global vseprozapis
                vseprozapis = vse

                indikate(kontakt_indicator,kontakt_page)

            def prvniho_vstup():
                global xx1
                global yy1
                global zz1
                xx1=Entry(menu_frame)
                xx1.grid(row=1,column=1,padx=10,pady=10)
                xx1.configure(width=10, bg="#fffaa7",font=("40",15))
                xx1.focus()
                xx1.get()

                yy1=Entry(menu_frame)
                yy1.grid(row=1,column=2,padx=10,pady=10)
                yy1.configure(width=10, bg="#fffaa7",font=("40",15))
                yy1.get()

                zz1=Entry(menu_frame)
                zz1.grid(row=1,column=3,padx=10,pady=10)
                zz1.configure(width=10, bg="#fffaa7",font=("40",15))
                zz1.get()

                p1=Label(menu_frame,text="p1", bg="#66c4ff")
                p1.configure(width=3, height=1,font=("40",20))
                p1.grid(row=1,column=0,padx=5,pady=5)

            # druht vstup
            def druhy_vstup():
                global xx2
                global yy2
                global zz2
                xx2=Entry(menu_frame)
                xx2.grid(row=2,column=1,padx=10,pady=10)
                xx2.configure(width=10, bg="#fffaa7",font=("40",15))
                xx2.get()

                yy2=Entry(menu_frame)
                yy2.grid(row=2,column=2,padx=10,pady=10)
                yy2.configure(width=10,bg="#fffaa7",font=("40",15))
                yy2.get()

                zz2=Entry(menu_frame)
                zz2.grid(row=2,column=3,padx=10,pady=10)
                zz2.configure(width=10,bg="#fffaa7",font=("40",15))
                zz2.get()

                p2=Label(menu_frame,text="p2", bg="#66c4ff")
                p2.configure(width=3, height=1,font=("40",20))
                p2.grid(row=2,column=0,padx=5,pady=5)

            #treti vstup
            def treti_vstup():
                global xx3
                global yy3
                global zz3
                xx3=Entry(menu_frame)
                xx3.grid(row=3,column=1,padx=10,pady=10)
                xx3.configure(width=10,bg="#fffaa7",font=("40",15))
                xx3.get()

                yy3=Entry(menu_frame)
                yy3.grid(row=3,column=2,padx=10,pady=10)
                yy3.configure(width=10,bg="#fffaa7",font=("40",15))
                yy3.get()

                zz3=Entry(menu_frame)
                zz3.grid(row=3,column=3,padx=10,pady=10)
                zz3.configure(width=10,bg="#fffaa7",font=("40",15))
                zz3.get()

                p3=Label(menu_frame,text="p3", bg="#66c4ff")
                p3.configure(width=3, height=1,font=("40",20))
                p3.grid(row=3,column=0,padx=5,pady=5)

            # ctvrty vstup
            def ctvrty_vstup():
                global xx4
                global yy4
                global zz4
                xx4=Entry(menu_frame)
                xx4.grid(row=4,column=1,padx=10,pady=10)
                xx4.configure(width=10,bg="#fffaa7",font=("40",15))
                xx4.get()

                yy4=Entry(menu_frame)
                yy4.grid(row=4,column=2,padx=10,pady=10)
                yy4.configure(width=10,bg="#fffaa7",font=("40",15))
                yy4.get()

                zz4=Entry(menu_frame)
                zz4.grid(row=4,column=3,padx=10,pady=10)
                zz4.configure(width=10,bg="#fffaa7",font=("40",15))
                zz4.get()

                p4=Label(menu_frame,text="p4", bg="#66c4ff")
                p4.configure(width=3, height=1,font=("40",20))
                p4.grid(row=4,column=0,padx=5,pady=5)

            #paty vstup
            def paty_vstup():
                global xx5
                global yy5
                global zz5
                xx5=Entry(menu_frame)
                xx5.grid(row=5,column=1,padx=10,pady=10)
                xx5.configure(width=10,bg="#fffaa7",font=("40",15))
                xx5.get()

                yy5=Entry(menu_frame)
                yy5.grid(row=5,column=2,padx=10,pady=10)
                yy5.configure(width=10,bg="#fffaa7",font=("40",15))
                yy5.get()

                zz5=Entry(menu_frame)
                zz5.grid(row=5,column=3,padx=10,pady=10)
                zz5.configure(width=10,bg="#fffaa7",font=("40",15))
                zz5.get()

                p5=Label(menu_frame,text="p5", bg="#66c4ff")
                p5.configure(width=3, height=1,font=("40",20))
                p5.grid(row=5,column=0,padx=5,pady=5)

            #sesty vstup
            def sesty_vstup():
                global xx6
                global yy6
                global zz6
                xx6=Entry(menu_frame)
                xx6.grid(row=6,column=1,padx=10,pady=10)
                xx6.configure(width=10,bg="#fffaa7",font=("40",15))
                xx6.get()

                yy6=Entry(menu_frame)
                yy6.grid(row=6,column=2,padx=10,pady=10)
                yy6.configure(width=10,bg="#fffaa7",font=("40",15))
                yy6.get()

                zz6=Entry(menu_frame)
                zz6.grid(row=6,column=3,padx=10,pady=10)
                zz6.configure(width=10,bg="#fffaa7",font=("40",15))
                zz6.get()

                p6=Label(menu_frame,text="p6", bg="#66c4ff")
                p6.configure(width=3, height=1,font=("40",20))
                p6.grid(row=6,column=0,padx=5,pady=5)

                #sedmi vstup
            def sedmi_vstup():
                global xx7
                global yy7
                global zz7
                xx7=Entry(menu_frame)
                xx7.grid(row=7,column=1,padx=10,pady=10)
                xx7.configure(width=10,bg="#fffaa7",font=("40",15))
                xx7.get()

                yy7=Entry(menu_frame)
                yy7.grid(row=7,column=2,padx=10,pady=10)
                yy7.configure(width=10,bg="#fffaa7",font=("40",15))
                yy7.get()

                zz7=Entry(menu_frame)
                zz7.grid(row=7,column=3,padx=10,pady=10)
                zz7.configure(width=10,bg="#fffaa7",font=("40",15))
                zz7.get()

                p7=Label(menu_frame,text="p7", bg="#66c4ff")
                p7.configure(width=3, height=1,font=("40",20))
                p7.grid(row=7,column=0,padx=5,pady=5)

                #osmi vstup
            def osmi_vstup():
                global xx8
                global yy8
                global zz8
                xx8=Entry(menu_frame)
                xx8.grid(row=8,column=1,padx=10,pady=10)
                xx8.configure(width=10,bg="#fffaa7",font=("40",15))
                xx8.get()

                yy8=Entry(menu_frame)
                yy8.grid(row=8,column=2,padx=10,pady=10)
                yy8.configure(width=10,bg="#fffaa7",font=("40",15))
                yy8.get()

                zz8=Entry(menu_frame)
                zz8.grid(row=8,column=3,padx=10,pady=10)
                zz8.configure(width=10,bg="#fffaa7",font=("40",15))
                zz8.get()

                p8=Label(menu_frame,text="p8", bg="#66c4ff")
                p8.configure(width=3, height=1,font=("40",20))
                p8.grid(row=8,column=0,padx=5,pady=5)

                #devaty vstup
            def devaty_vstup():
                global xx9
                global yy9
                global zz9
                xx9=Entry(menu_frame)
                xx9.grid(row=9,column=1,padx=10,pady=10)
                xx9.configure(width=10,bg="#fffaa7",font=("40",15))
                xx9.get()

                yy9=Entry(menu_frame)
                yy9.grid(row=9,column=2,padx=10,pady=10)
                yy9.configure(width=10,bg="#fffaa7",font=("40",15))
                yy9.get()

                zz9=Entry(menu_frame)
                zz9.grid(row=9,column=3,padx=10,pady=10)
                zz9.configure(width=10,bg="#fffaa7",font=("40",15))
                zz9.get()

                p9=Label(menu_frame,text="p9", bg="#66c4ff")
                p9.configure(width=3, height=1,font=("40",20))
                p9.grid(row=9,column=0,padx=5,pady=5)

                #edsaty vstup
            def desaty_vstup():
                global xx10
                global yy10
                global zz10
                xx10=Entry(menu_frame)
                xx10.grid(row=10,column=1,padx=10,pady=10)
                xx10.configure(width=10,bg="#fffaa7",font=("40",15))
                xx10.get()

                yy10=Entry(menu_frame)
                yy10.grid(row=10,column=2,padx=10,pady=10)
                yy10.configure(width=10,bg="#fffaa7",font=("40",15))
                yy10.get()

                zz10=Entry(menu_frame)
                zz10.grid(row=10,column=3,padx=10,pady=10)
                zz10.configure(width=10,bg="#fffaa7",font=("40",15))
                zz10.get()

                p10=Label(menu_frame,text="p10", bg="#66c4ff")
                p10.configure(width=3, height=1,font=("40",20))
                p10.grid(row=10,column=0,padx=5,pady=5)

                #jedenact vstup
            def jedenacty_vstup():
                global xx11
                global yy11
                global zz11
                xx11=Entry(menu_frame)
                xx11.grid(row=11,column=1,padx=10,pady=10)
                xx11.configure(width=10,bg="#fffaa7",font=("40",15))
                xx11.get()

                yy11=Entry(menu_frame)
                yy11.grid(row=11,column=2,padx=10,pady=10)
                yy11.configure(width=10,bg="#fffaa7",font=("40",15))
                yy11.get()

                zz11=Entry(menu_frame)
                zz11.grid(row=11,column=3,padx=10,pady=10)
                zz11.configure(width=10,bg="#fffaa7",font=("40",15))
                zz11.get()

                p11=Label(menu_frame,text="p11", bg="#66c4ff")
                p11.configure(width=3, height=1,font=("40",20))
                p11.grid(row=11,column=0,padx=5,pady=5)

                #dvanact vstup
            def dvanacty_vstup():
                global xx12
                global yy12
                global zz12
                xx12=Entry(menu_frame)
                xx12.grid(row=12,column=1,padx=10,pady=10)
                xx12.configure(width=10,bg="#fffaa7",font=("40",15))
                xx12.get()

                yy12=Entry(menu_frame)
                yy12.grid(row=12,column=2,padx=10,pady=10)
                yy12.configure(width=10,bg="#fffaa7",font=("40",15))
                yy12.get()

                zz12=Entry(menu_frame)
                zz12.grid(row=12,column=3,padx=10,pady=10)
                zz12.configure(width=10,bg="#fffaa7",font=("40",15))
                zz12.get()

                p12=Label(menu_frame,text="p12", bg="#66c4ff")
                p12.configure(width=3, height=1,font=("40",20))
                p12.grid(row=12,column=0,padx=5,pady=5)
            
            if n==0:
                messagebox.showerror("chyba","Napiš víc jak nula")
            elif n==1:
                prvniho_vstup(),druhy_vstup()
            elif n==2:
                prvniho_vstup(),druhy_vstup(),treti_vstup()
            elif n==3:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup()
            elif n==4:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup()
            elif n==5:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup(),sesty_vstup() 
            elif n==6:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup(),sesty_vstup(),sedmi_vstup()  
            elif n==7:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup(),sesty_vstup(),sedmi_vstup(),osmi_vstup()  
            elif n==8:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup(),sesty_vstup(),sedmi_vstup(),osmi_vstup(),devaty_vstup()
            elif n==9:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup(),sesty_vstup(),sedmi_vstup(),osmi_vstup(),devaty_vstup(),desaty_vstup()
            elif n==10:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup(),sesty_vstup(),sedmi_vstup(),osmi_vstup(),devaty_vstup(),desaty_vstup(),jedenacty_vstup()
            elif n==11:
                prvniho_vstup(),druhy_vstup(),treti_vstup(),ctvrty_vstup(),paty_vstup(),sesty_vstup(),sedmi_vstup(),osmi_vstup(),devaty_vstup(),desaty_vstup(),jedenacty_vstup(),dvanacty_vstup()    
            
            #popisky
            osax=Label(menu_frame,text="X", bg="#66c4ff")
            osax.configure(width=10, height=1,font=("40",20))
            osax.grid(row=0,column=1,padx=10,pady=10)

            osay=Label(menu_frame,text="Y", bg="#66c4ff")
            osay.configure(width=10, height=1,font=("40",20))
            osay.grid(row=0,column=2,padx=10,pady=10)

            osaz=Label(menu_frame,text="Z", bg="#66c4ff")
            osaz.configure(width=10, height=1,font=("40",20))
            osaz.grid(row=0,column=3,padx=10,pady=10)  

            tlacitko=Button(menu_frame,width=15, text="Počítej" ,command=pocitej)
            tlacitko.grid(row=13,column=3,padx=10,pady=10)
            tlacitko.configure(width=9,height=1,font=("40",15))
    # konec mozku
        



        def kontakt_page():
            kontakt_frame=tk.Frame(main_frame)
            konf=tk.Frame(main_frame)
            konf.pack(side=BOTTOM)
            konf.propagate(False)
            konf.configure(height=50,width=700)

            hkonf=tk.Frame(main_frame)
            hkonf.pack(side=TOP)
            hkonf.propagate(False)
            hkonf.configure(height=50,width=700)
            
            lb=tk.Label(hkonf,text="Vypočítané hodnoty L R A",font=("Bold",30))
            lb.grid(row=0,column=0)
            kontakt_frame.pack(pady=20)

            #global vse    
            vsep = vse
            
            i=1
            for vsep in vsep: 
                for j in range(len(vsep)):
                    e = Entry(kontakt_frame,width=10,bg="#fffaa7",font=("40",15)) 
                    e.grid(row=1+j, column=i,padx=10,pady=10) 
                    e.insert(END, vsep[j])
                i=i+1
            # label delky
            delky=Label(kontakt_frame,text="délky", bg="#66c4ff")
            delky.configure(width=10, height=1,font=("40",20))
            delky.grid(row=0,column=1,padx=10,pady=10)


            #rotace
            rotace=Label(kontakt_frame,text="rotace", bg="#66c4ff")
            rotace.grid(row=0,column=2,padx=10,pady=10)
            rotace.configure(width=10, height=1,font=("40",20))


            #label uhly
            uhel=Label(kontakt_frame,text="úhly", bg="#66c4ff")
            uhel.grid(row=0,column=3,padx=10,pady=10)
            uhel.configure(width=10, height=1,font=("40",20))

            delk=tk.Label(konf,text=(f"Teoretická délka rovné trubky:\n {delka_trubky}"),font=("Bold",30))
            delk.grid(row=12,column=1)


        def about_page():
            about_frame=tk.Frame(main_frame)
            konf=tk.Frame(main_frame)
            konf.pack(side=BOTTOM)
            konf.propagate(False)
            konf.configure(height=50,width=700)

            hkonf=tk.Frame(main_frame)
            hkonf.pack(side=TOP)
            hkonf.propagate(False)
            hkonf.configure(height=50,width=700)            
            
            lb=tk.Label(hkonf,text="Reverzní výpočet L R A",font=("Bold",30))
            lb.grid(row=0,column=0)
            about_frame.pack(pady=20)  

            global vserev   

            delkyhr=delkyh[:n]
            delkyhr.reverse()
            rotacehr=rotaceh[:n-1]
            rotacehr.reverse()
            rotacehr.insert(0,"0")
            uhlyr=uhly[:n-1]
            uhlyr.reverse()
            vserev=[delkyhr,rotacehr[:n-1],uhlyr]
            
            i=1
            for vserev in vserev: 
                for h in range(len(vserev)):
                    e = Entry(about_frame,width=10,bg="#fffaa7",font=("40",15)) 
                    e.grid(row=1+h, column=i,padx=10,pady=10) 
                    e.insert(END, vserev[h])
                i=i+1
            # label delky
            delky=Label(about_frame,text="délky", bg="#66c4ff")
            delky.configure(width=10, height=1,font=("40",20))
            delky.grid(row=0,column=1,padx=10,pady=10)

            #rotace
            rotace=Label(about_frame,text="rotace", bg="#66c4ff")
            rotace.grid(row=0,column=3,padx=10,pady=10)
            rotace.configure(width=10, height=1,font=("40",20))

            #label uhly
            uhel=Label(about_frame,text="úhly", bg="#66c4ff")
            uhel.grid(row=0,column=2,padx=10,pady=10)
            uhel.configure(width=10, height=1,font=("40",20))

            delk=tk.Label(konf,text=(f"Teoretická délka rovné trubky:\n {delka_trubky}"),font=("Bold",30))
            delk.grid(row=12,column=1)

        def save_page():
            save_frame=tk.Frame(main_frame)


            def tlsave():
                global reference
                reference=sreferok.get()
                #rr = int(reference)
                if reference=="":
                    messagebox.showerror("chyba,zapiš referenci")

                #if len(reference)>10:
                 #   messagebox.showerror("max deset znaku")  
                      

                with open("reference.txt","a") as f:
                    kooooo = koordinaty[:n+1]
                    q = str(kooooo)
                    nn = str(n)
                    rad = str(radius)
                    dt = str(delka_trubky)
                    vs = vseprozapis
                    vsw = []
                   
                    for x in vs:
                        x.insert(0,"/")
                        vsw.append(x)
                    vsw = str(vsw)    
                    yapis=reference+"                                     ;"+nn+";"+rad+";"+q+";"+vsw+";"+dt
                                       
                    if yapis.endswith("\n"):
                        f.write(f"{yapis}")
                    else:
                        f.write(f"{yapis}\n")
                
                sreferok.delete(0,END)    

                restart()


            savelb=tk.Label(save_frame,text="Zadej číslo reference",font=("Bold",30))
            savelb.grid(row=0,column=0)
            save_frame.pack(pady=20)  
         
            sreferok=Entry(save_frame)
            sreferok.grid(row=1,column=0)
            sreferok.configure(width=10,bg="#fffaa7",font=("40",20))
            

            stla=Button(save_frame,width=15, text="uloz",command=tlsave)
            stla.grid(row=2,column=0,padx=10,pady=10)
            stla.configure(width=9,height=1,font=("40",15))            



        def hide_indikacion():
            home_indicator.config(bg="blue")
            menu_indicator.config(bg="blue")
            kontakt_indicator.config(bg="blue")
            about_indicator.config(bg="blue")
            save_indicator.config(bg="blue")

        def delete_pages():
            for frame in main_frame.winfo_children():
                frame.destroy() 
                

        def indikate(lb,page):
            hide_indikacion()
            lb.config(bg="black")
            delete_pages()
            page()

        def restart():
            for frame in okno.winfo_children():
                frame.destroy()
            aaa()

        #Tlacitkovy frame new
        options_frame=tk.Frame(okno,bg="blue")
        # tl. jedna
        home_btn=tk.Button(options_frame,text="Nový",font=("Bold",15),fg="black",bg="blue", bd=0,command=lambda:indikate(home_indicator,home_page))
        home_btn.place(x=10,y=50)
        home_indicator=tk.Label(options_frame,text=" ",bg="blue")
        home_indicator.place(x=3,y=50,width=5,height=40)
        #tla. dve
        menu_btn=tk.Button(options_frame,text="X Y Z",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(menu_indicator,menu_page))
        menu_btn.place(x=10,y=100)
        menu_indicator=tk.Label(options_frame,text=" ",bg="blue")
        menu_indicator.place(x=3,y=100,width=5,height=40)
        # tla.tri
        kontakt_btn=tk.Button(options_frame,text="L R A",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(kontakt_indicator,kontakt_page))
        kontakt_btn.place(x=10,y=150)
        kontakt_indicator=tk.Label(options_frame,text=" ",bg="blue")
        kontakt_indicator.place(x=3,y=150,width=5,height=40)
        #tlac. ctyry
        about_btn=tk.Button(options_frame,text="Reverz",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(about_indicator,about_page))
        about_btn.place(x=10,y=200)
        about_indicator=tk.Label(options_frame,text=" ",bg="blue")
        about_indicator.place(x=3,y=200,width=5,height=40)
        #tlac. pet
        save_btn=tk.Button(options_frame,text="Uložit",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(save_indicator,save_page))
        save_btn.place(x=10,y=250)
        save_indicator=tk.Label(options_frame,text=" ",bg="blue")
        save_indicator.place(x=3,y=250,width=5,height=40)



        back_btn = tk.Button(options_frame,text= " << zpět << ",font=("Bold",15),fg="black",bd=0,bg="blue",command=restart)
        back_btn.place(x=5,y=500)

        options_frame.pack(side=tk.LEFT)
        options_frame.pack_propagate(False)
        options_frame.configure(width=200,height=700)
        # Pracovni fram 
        main_frame=tk.Frame(okno,highlightthickness=5,highlightbackground="black")

        main_frame.pack(side=RIGHT)
        main_frame.propagate(False)
        main_frame.configure(height=800,width=700)

        home_page()
#konec okna new

    def opened():
        def home_page():
            home_frame=tk.Frame(main_frame)
            
#### najdi prvni hledani   
#           mazání reference       
        

                         
                


        #načtní z listu do promněné                   
            def nacti():
                global nacteno
                nacteno = (list_box.get(ANCHOR))
                nacteno = nacteno.split(";")
                na_ref = nacteno[0]
                poc_delek = nacteno[1]
                nac_radius = nacteno[2]
                nac_kordin = nacteno[3]
                nac_delka = nacteno[5]

                delete_pages()
                indikate(menu_indicator,menu_page)
            
            def deleteref():
                list_box.delete(ANCHOR)

                with open("reference.txt","w") as file:
                    #global radek

                    li_box=list_box.get(0,END)
                    for radek in li_box:
                        
                        if radek.endswith("\n"):
                            file.write(f"{radek}")
                        else:    
                            file.write(f"{radek}\n")
                # Maže textový soubor s poznámkamy
                na_ref = 0
                na_ref = nacteno[0]  
                        
                import os
                if os.path.exists(f"{na_ref[0:8]}.txt"):
                    os.remove(f"{na_ref[0:8]}.txt")
                else:
                    print("The file does not exist")  


            lb=tk.Label(home_frame,text="najdi referenci",font=("Bold",30))
            lb.grid(row=0,column=1)
            home_frame.pack(pady=20)

            delete_btn = tk.Button(home_frame,text= "Smazat",command=deleteref)
            delete_btn.grid(row=3,column=0,padx=10,pady=10)
            delete_btn.configure(width=9,height=1,font=("40",15))

            nactu_btn = tk.Button(home_frame,text= "nacti",command=nacti)
            nactu_btn.grid(row=3,column=2,padx=10,pady=10)
            nactu_btn.configure(width=9,height=1,font=("40",15))
           
            list_box=Listbox(home_frame,height=15,width=15,borderwidth=3,font=(10,"20"))
            list_box.grid(row=2,column=1, sticky=tk.EW) 
            
            scrollbar = tk.Scrollbar(home_frame, orient='vertical', command=list_box.yview)
            scrollbar.grid(row=2, column=2, sticky=tk.NS)
            list_box['yscrollcommand'] = scrollbar.set
            
            #search_str = StringVar()
            vyber_var = StringVar()
            vyber_var.trace("w",lambda name, index, mod:update_list())
            vyber = Entry(home_frame, textvariable=vyber_var,width=25,font=("40",15))
            vyber.focus()
            vyber.grid(row=1,column=1,padx=10,pady=10)
            
            
            def update_list():
                term = vyber_var.get()                
                list_box.delete(0, END)
            #Načtení reference z txt
                try:
                    with open("reference.txt", "r" ) as file:
                        global listref 
                        listref = []
                        for one_line in file:
                            listref.append(one_line)
                            one_line=(one_line) 
                            if term.lower() in one_line.lower():                  
                                list_box.insert(0,one_line)
                                                            
                except:
                    print("chyba co neres")  
            update_list()

    
        def menu_page():
            menu_frame=tk.Frame(main_frame)
            konf=tk.Frame(main_frame)
            konf.pack(side=BOTTOM)
            konf.propagate(False)
            konf.configure(height=50,width=700)

            hkonf=tk.Frame(main_frame)
            hkonf.pack(side=TOP)
            hkonf.propagate(False)
            hkonf.configure(height=50,width=700)

            nac_kordin = nacteno[3] 
            na_ref = nacteno[0]
            na_ref = na_ref[0:8]
            nacd = nacteno[5]
            
            lb=tk.Label(hkonf,text=(f"Načtená reference: {na_ref}"),font=("Bold",30))
            lb.grid(row=0,column=1)
            menu_frame.pack(pady=20)
            #label X
            axx=Label(menu_frame,text="X", bg="#66c4ff")
            axx.configure(width=10, height=1,font=("40",20))
            axx.grid(row=1,column=0,padx=10,pady=10)

            #Y
            ayy=Label(menu_frame,text="Y", bg="#66c4ff")
            ayy.grid(row=1,column=1,padx=10,pady=10)
            ayy.configure(width=10, height=1,font=("40",20))

            #label Z
            azz=Label(menu_frame,text="Z", bg="#66c4ff")
            azz.grid(row=1,column=2,padx=10,pady=10)
            azz.configure(width=10, height=1,font=("40",20))

            delk=tk.Label(konf,text=(f"Teoretická délka rovné trubky:\n {nacd}"),font=("Bold",30))
            delk.grid(row=12,column=1)
            koor = nac_kordin
            koor = koor.replace("]","")
            koor = koor.replace("[","")
                      
            ppp=[]
            for e in koor.split(","):
               ppp.append(float(e))
            global kooor  
            kooor = []
            v1 = ppp[:3]
            v2 = ppp[3:6]
            v3 = ppp[6:9]
            v4 = ppp[9:12]
            v5 = ppp[12:15]
            v6 = ppp[15:18]
            v7 = ppp[18:21]
            v8 = ppp[21:24]
            v9 = ppp[24:27]
            v10 = ppp[27:30]
            v11 = ppp[30:33]
            v12 = ppp[33:36]
            
            kooor = [v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12]    
                   
            vsep = kooor
            i=1
            for vsep in vsep: 
                for j in range(len(vsep)):
                    e = Entry(menu_frame,width=10,bg="#fffaa7",font=("40",15)) 
                    e.grid(row=1+i, column=j,padx=10,pady=10) 
                    e.insert(END, vsep[j])
                i=i+1
               

        



        def kontakt_page():
            kontakt_frame=tk.Frame(main_frame)
            konf=tk.Frame(main_frame)
            konf.pack(side=BOTTOM)
            konf.propagate(False)
            konf.configure(height=50,width=700) 

            hkonf=tk.Frame(main_frame)
            hkonf.pack(side=TOP)
            hkonf.propagate(False)
            hkonf.configure(height=50,width=700)

            nac_kordin = nacteno[4]
            na_n = nacteno[1]
            #na_rad = nacteno[2] 
            na_ref = nacteno[0]
            na_ref = na_ref[0:8]
            nacd =nacteno[5]
            lb=tk.Label(hkonf,text=(f"Načtená reference: {na_ref}"),font=("Bold",30))
            lb.grid(row=0,column=1)
            kontakt_frame.pack(pady=20)



            # label delky
            delky=Label(kontakt_frame,text="délky", bg="#66c4ff")
            delky.configure(width=10, height=1,font=("40",20))
            delky.grid(row=1,column=0,padx=10,pady=10)


            #rotace
            rotace=Label(kontakt_frame,text="rotace", bg="#66c4ff")
            rotace.grid(row=1,column=1,padx=10,pady=10)
            rotace.configure(width=10, height=1,font=("40",20))


            #label uhly
            uhel=Label(kontakt_frame,text="úhly", bg="#66c4ff")
            uhel.grid(row=1,column=2,padx=10,pady=10)
            uhel.configure(width=10, height=1,font=("40",20))

            delk=tk.Label(konf,text=(f"Teoretická délka rovné trubky:\n {nacd}"),font=("Bold",30))
            delk.grid(row=12,column=1)

            koor = nac_kordin
            koor = koor.replace("]","")
            koor = koor.replace("[","")
            koor = koor.replace("'","")
            koor = koor.replace("\n","")
             
            ppp=[]           
            for e in koor.split("/,"):
                e.replace("/","")
                ppp.append(e)
            
            oo1 = []
            o1 = ppp[1]
            for s in o1.split(","):
                oo1.append(s)
                
            oo2 = []            
            o2 = ppp[2]
            for s in o2.split(","):
                oo2.append(s)

            oo3 = []
            o3 = ppp[3]
            for s in o3.split(","):
                oo3.append(s)

 
            global ooo 
            ooo = [] 
            ooo = [oo1[:-1],oo2[:-1],oo3]

             
        
            vsep = ooo
            i=0
            for vsep in vsep: 
                for j in range(len(vsep)):
                    e = Entry(kontakt_frame,width=10,bg="#fffaa7",font=("40",15)) 
                    e.grid(row=2+j, column=i,padx=10,pady=10) 
                    e.insert(END, vsep[j])
                i=i+1


        def about_page():
            about_frame=tk.Frame(main_frame)
            konf=tk.Frame(main_frame)
            konf.pack(side=BOTTOM)
            konf.propagate(False)
            konf.configure(height=50,width=700)

            hkonf=tk.Frame(main_frame)
            hkonf.pack(side=TOP)
            hkonf.propagate(False)
            hkonf.configure(height=50,width=700)

            na_ref = nacteno[0]
            na_ref = na_ref[0:8]
            na_n = nacteno[1]
            nac_kordin = nacteno[4]
            nacd = nacteno[5]
            lb=tk.Label(hkonf,text=(f"Načtená reference: {na_ref}"),font=("Bold",30))
            lb.grid(row=0,column=1)
            about_frame.pack(pady=20) 


            koor = nac_kordin
            koor = koor.replace("]","")
            koor = koor.replace("[","")
            koor = koor.replace("'","")
            koor = koor.replace("\n","")
             
            ppp=[]           
            for e in koor.split("/,"):
                e.replace("/","")
                ppp.append(e)
            
            oo1 = []
            o1 = ppp[1]
            for s in o1.split(","):
                oo1.append(s)
                
            oo2 = []            
            o2 = ppp[2]
            for s in o2.split(","):
                oo2.append(s)

            oo3 = []
            o3 = ppp[3]
            for s in o3.split(","):
                oo3.append(s)
 
            global ooo 
            ooo = [] 
            ooo = [oo1[:-1],oo2[:-1],oo3]
            n = int(na_n)
            global vserevb
            vserevb=[]
            delkyhrb=oo1[:n]
            delkyhrb.reverse()
            rotacehrb=oo2[:n-1]
            rotacehrb.reverse()
            rotacehrb.insert(0,"0")
            uhlyrb=oo3[:n-1]
            uhlyrb.reverse()
            vserevb=[delkyhrb,rotacehrb[:n-1],uhlyrb]
            
            i=0
            for vserev in vserevb: 
                for h in range(len(vserev)):
                    e = Entry(about_frame,width=10,bg="#fffaa7",font=("40",15)) 
                    e.grid(row=2+h, column=i,padx=10,pady=10) 
                    e.insert(END, vserev[h])
                i=i+1
            # label delky
            delky=Label(about_frame,text="délky", bg="#66c4ff")
            delky.configure(width=10, height=1,font=("40",20))
            delky.grid(row=1,column=0,padx=10,pady=10)

            #rotace
            rotace=Label(about_frame,text="rotace", bg="#66c4ff")
            rotace.grid(row=1,column=1,padx=10,pady=10)
            rotace.configure(width=10, height=1,font=("40",20))

            #label uhly
            uhel=Label(about_frame,text="úhly", bg="#66c4ff")
            uhel.grid(row=1,column=2,padx=10,pady=10)
            uhel.configure(width=10, height=1,font=("40",20))

            delk=tk.Label(konf,text=(f"Teoretická délka rovné trubky:\n {nacd}"),font=("Bold",30))
            delk.grid(row=12,column=1)


        def save_page():
            save_frame=tk.Frame(main_frame)

            na_ref = nacteno[0]
            na_ref = na_ref[0:8]

            savelb=tk.Label(save_frame,text=(f"Načtená reference: {na_ref}"),font=("Bold",30))
            savelb.grid(row=0,column=0)
            save_frame.pack(pady=20) 


            def save_file():
                obsah=text_okno.get("1.0",END) 
                                

                with open(f"{na_ref}.txt","w") as file:
                    file.write(obsah)
               

            text_okno = Text(save_frame,height=17,width=40,font=("Bold",20)) 
            text_okno.grid(row=1,column=0)
            #vytvoří složku
            
            with open(f"{na_ref}.txt","a"):
                pass

            with open(f"{na_ref}.txt","r") as file:
                    for oneline in file:
                        text_okno.insert(END,oneline)
                                                            

            uloz_btn = Button(save_frame,width=15, text="ulož",command=lambda:save_file())
            uloz_btn.grid(row=2,column=0,padx=10,pady=10)
            uloz_btn.configure(width=9,height=1,font=("40",15))
         

        def hide_indikacion():
            home_indicator.config(bg="blue")
            menu_indicator.config(bg="blue")
            kontakt_indicator.config(bg="blue")
            about_indicator.config(bg="blue")
            save_indicator.config(bg="blue")

        def delete_pages():
            for frame in main_frame.winfo_children():
                frame.destroy() 
                

        def indikate(lb,page):
            hide_indikacion()
            lb.config(bg="black")
            delete_pages()
            page()

        def restart():
            for frame in okno.winfo_children():
                frame.destroy()
            aaa()

        #Tlacitkovy frame new
        options_frame=tk.Frame(okno,bg="blue")
        # tl. jedna
        home_btn=tk.Button(options_frame,text="Otevři",font=("Bold",15),fg="black",bg="blue", bd=0,command=lambda:indikate(home_indicator,home_page))
        home_btn.place(x=10,y=50)
        home_indicator=tk.Label(options_frame,text=" ",bg="blue")
        home_indicator.place(x=3,y=50,width=5,height=40)
        #tla. dve
        menu_btn=tk.Button(options_frame,text="X Y Z",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(menu_indicator,menu_page))
        menu_btn.place(x=10,y=100)
        menu_indicator=tk.Label(options_frame,text=" ",bg="blue")
        menu_indicator.place(x=3,y=100,width=5,height=40)
        # tla.tri
        kontakt_btn=tk.Button(options_frame,text="L R A",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(kontakt_indicator,kontakt_page))
        kontakt_btn.place(x=10,y=150)
        kontakt_indicator=tk.Label(options_frame,text=" ",bg="blue")
        kontakt_indicator.place(x=3,y=150,width=5,height=40)
        #tlac. ctyry
        about_btn=tk.Button(options_frame,text="Reverz",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(about_indicator,about_page))
        about_btn.place(x=10,y=200)
        about_indicator=tk.Label(options_frame,text=" ",bg="blue")
        about_indicator.place(x=3,y=200,width=5,height=40)
        #tlac. pet
        save_btn=tk.Button(options_frame,text="Poznámky",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(save_indicator,save_page))
        save_btn.place(x=10,y=250)
        save_indicator=tk.Label(options_frame,text=" ",bg="blue")
        save_indicator.place(x=3,y=250,width=5,height=40)



        back_btn = tk.Button(options_frame,text= " << zpět << ",font=("Bold",15),fg="black",bd=0,bg="blue",command=restart)
        back_btn.place(x=5,y=500)

        options_frame.pack(side=tk.LEFT)
        options_frame.pack_propagate(False)
        options_frame.configure(width=200,height=700)
        # Pracovni fram 
        main_frame=tk.Frame(okno,highlightthickness=5,highlightbackground="black")

        main_frame.pack(side=RIGHT)
        main_frame.propagate(False)
        main_frame.configure(height=800,width=700)

        home_page()


# hlavni okno

    def kontakt_page():
        kontakt_frame=tk.Frame(main_frame)
        #delete_pages()
        delete_optionpages()
        new()


    def about_page():
        about_frame=tk.Frame(main_frame)
        
 
        delete_optionpages()
        opened()


    def hide_indikacion():
        kontakt_indicator.config(bg="blue")
        about_indicator.config(bg="blue")

    def delete_optionpages():
        for frame in okno.winfo_children():
            frame.destroy()    

    def delete_pages():
        for frame in main_frame.winfo_children():
            frame.destroy()

    def indikate(lb,page):
        hide_indikacion()
        lb.config(bg="black")
        delete_pages()
        page()
            
    #Tlacitkovy frame
    optionss_frame=tk.Frame(okno,bg="blue")
    # tla.jedna new
    kontakt_btn=tk.Button(optionss_frame,text="NEW",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(kontakt_indicator,kontakt_page))
    kontakt_btn.place(x=10,y=50)
    kontakt_indicator=tk.Label(optionss_frame,text=" ",bg="blue")
    kontakt_indicator.place(x=3,y=50,width=5,height=40)
    #tlac. dva new
    about_btn=tk.Button(optionss_frame,text="OPEN",font=("Bold",15),fg="black",bd=0,bg="blue",command=lambda:indikate(about_indicator,about_page))
    about_btn.place(x=10,y=100)
    about_indicator=tk.Label(optionss_frame,text=" ",bg="blue")
    about_indicator.place(x=3,y=100,width=5,height=40)

    optionss_frame.pack(side=tk.LEFT)
    optionss_frame.pack_propagate(False)
    optionss_frame.configure(width=80,height=700)
    # Pracovni fram 
    main_frame=tk.Frame(okno,highlightthickness=5,highlightbackground="black")

    main_frame.pack(side=RIGHT)
    main_frame.propagate(False)
    main_frame.configure(height=820,width=700)


    
    #lablogo = Label(main_frame,image=logo)
    #lablogo.place(x=0,y=200)
    uhel=Label(main_frame,text="<<<< Začni tady <<<<",font=("Bold",35))
    uhel.place(x=100,y=50)


aaa()        

okno.mainloop()
