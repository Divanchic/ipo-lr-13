from TransportCompany import TransportCompany as T
from Client import Client as clint
from Vehicle import Vehicle as vh
from tkinter import *
from tkinter import ttk
from Ship import Ship as sp
from Van import Van as vn

TC = T("ТК 'Железо-стале-шлако-блок'")

d = clint("ivan", 10, True)
f = clint("fedya", 74, True)
TC.add_client(d)
TC.add_client(f)
sa = sp(10, "asd")
TC.add_vehicle(sa)
a = [12, 11, 134 ,14]
columns = ("name", "cargo_weight", "is_vip")
column_2 = ("Type", "Name or Refr")
people = [("Tom", 38, "tom@email.com"), ("Bob", 42, "bob@email.com"), ("Sam", 28, "sam@email.com")]


window = Tk()
window.title("Упаси господь мою грешную душу")
window.geometry('400x250')
tab_control = ttk.Notebook(window)

tab1 = ttk.Frame(tab_control)
tab2 = ttk.Frame(tab_control)
tab3 = ttk.Frame(tab_control)
tab4 = ttk.Frame(tab_control)
tab5 = ttk.Frame(tab_control)
tab6 = ttk.Frame(tab_control)

tab_control.add(tab1, text='Клиенты')
tab_control.add(tab2, text='Транспорт')
tab_control.add(tab3, text='Добавить клиента')
tab_control.add(tab4, text='Добавить транспорт')
tab_control.add(tab5, text='Оптимизировать груз по Транспортных Средствам')
tab_control.add(tab6, text='Выход их программы')

#первое начало
tree = ttk.Treeview(tab1, columns=columns, show="headings")
tree.pack(fill=BOTH, expand=1)
tree.heading("name", text="")
tree.heading("cargo_weight", text="")
tree.heading("is_vip", text="")

tree.column("#1", stretch=NO, width=70)
tree.column("#2", stretch=NO, width=60)
tree.column("#3", stretch=NO, width=100)

for person in TC.clients:
    a=[]
    a.append(person.name)
    a.append(person.cargo_weight)
    a.append(person.is_vip)
    tree.insert("", END, values=a)
#первое конец
#второе начало
tre = ttk.Treeview(tab2, columns=column_2, show="headings")
tre.pack(fill=BOTH, expand=1)
tre.heading("Type", text="")
tre.heading("Name or Refr", text="")


tre.column("#1", stretch=NO, width=70)
tre.column("#2", stretch=NO, width=60)


for veh in TC.vehicles:
    a=[]
    if type(veh) is sp:
        a.append("Корабль")
        a.append(veh.name)
    else:
        a.append("Фура")
        a.append(veh.is_refrigerated)
    tre.insert("", END, values=a)
#второе конец
tab_control.pack(expand=2)
#третье начало
def clin():

    if selected.get()==1:
        vip = True
    else:
        vip = False
    cln = clint(txt.get(), spin.get(), vip)
    TC.add_client(cln)
    b = []
    b.append(txt.get())
    b.append(spin.get())
    b.append(vip)
    tree.insert("", END, values=b)
    txt.delete(0, END)
    spin.delete(0, END)

lbl = Label(tab3, text="Впишите имя клиента")
lbl.grid(column=0, row=0)

txt = Entry(tab3,width=10)
txt.grid(column=1, row=0)

spin = Spinbox(tab3, from_=0, to=100, width=5)
spin.grid(column=0, row=1)

selected = IntVar()
rad1 = Radiobutton(tab3, text='ВИП', value=1, variable=selected)
rad2 = Radiobutton(tab3, text='Обычный клиент', value=2, variable=selected)
rad1.grid(column=0, row=2)
rad2.grid(column=1, row=2)

btn = Button(tab3, text="Добавить клиента",width=20, command=clin)
btn.grid(column=1, row=4)
#третье конец

#четвертое начало

def veha():
    if selected.get() == 1:
        type_vh = "Корабль"
        vhcl = sp(spin.get(), txt.get())
    else:
        type_vh = "Фура"
    vhcl = vh(txt.get(), spin.get(), vip)
    TC.add_vehicle(vhcl)

    b = []
    b.append(txt.get())
    b.append(spin.get())
    b.append(vip)
    tree.insert("", END, values=b)
    txt.delete(0, END)
    spin.delete(0, END)

lbl = Label(tab3, text="Впишите имя клиента")
lbl.grid(column=0, row=0)

txt = Entry(tab3,width=10)
txt.grid(column=1, row=0)

spin = Spinbox(tab3, from_=0, to=100, width=5)
spin.grid(column=0, row=1)

selected = IntVar()
rad1 = Radiobutton(tab3, text='ВИП', value=1, variable=selected)
rad2 = Radiobutton(tab3, text='Обычный клиент', value=2, variable=selected)
rad1.grid(column=0, row=2)
rad2.grid(column=1, row=2)

btn = Button(tab3, text="Добавить клиента",width=20, command=clin)
btn.grid(column=1, row=4)
#четвертое конец

window.mainloop()