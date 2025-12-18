from TransportCompany import TransportCompany as T
from Client import Client as clint
from Vehicle import Vehicle as vh
from tkinter import *
from tkinter import ttk
from tkinter import Menu
from tkinter.ttk import Checkbutton
from tkinter import messagebox
from Ship import Ship as sp
from Van import Van as vn

TC = T("ТК 'Железо-стале-шлако-блок'")

columns = ("name", "cargo_weight", "is_vip")
column_2 = ("Type", "Name or Refr")


window = Tk()
window.title("Упаси господь мою грешную душу")
window.geometry('400x250')
tab_control = ttk.Notebook(window)

#тут делаем менюшку с командами и прописываем сами команды
def cargo():
    TC.optimize_cargo_distribution()
    for i in TC.vehicles:
        print(i)
        if i.clients_list:
            for c in i.clients_list:
                print(f" - {c.name}, груз: {c.cargo_weight}т")
        else:
            print("(пусто)")
def quit():
    window.destroy()
def bulshit():
    messagebox.showinfo('Заголовок заголовок', f'''Разработал Кудлаш Иван из 89 Группы МГКЦТ, находившийся 
    в неадекватном психологическом состоянии в следствии темпеарутры тела 39,2 
    и сложности выполнения данного задания. Боже, зачем ты покинул нас?''')

def save():
    save_txt = "Клиенты: "
    for i in TC.clients:
        save_txt += f"{i.name}, - {i.cargo_weight}, - {i.is_vip};"
    save_txt += "Транспорт: "
    for i in TC.vehicles:
        if type(i) is sp:
            save_txt += f"Корабль; Имя: {i.name}"
        else:
            save_txt += f"Фура; Есть ли холодильник: {i.is_refrigerated}"

    my_file = open("Save.txt", "w+", encoding = "UTF-8")
    my_file.write(save_txt)
    my_file.close()

menu = Menu(window)
new_item = Menu(menu)
new_item.add_command(label='Сохранить в файл', command=save)
new_item.add_command(label='Распределение груза', command=cargo)
new_item.add_command(label='Выйти из программы', command=quit)
new_item.add_command(label='О программе', command=bulshit)
menu.add_cascade(label='Меню', menu=new_item)
window.config(menu=menu)


#тут делаем 4 таба
tab1 = ttk.Frame(tab_control)
tab2 = ttk.Frame(tab_control)
tab3 = ttk.Frame(tab_control)
tab4 = ttk.Frame(tab_control)


tab_control.add(tab1, text='Клиенты')
tab_control.add(tab2, text='Транспорт')
tab_control.add(tab3, text='Добавить клиента')
tab_control.add(tab4, text='Добавить транспорт')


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

spin = Spinbox(tab3, from_=0, to=10000, width=5)
spin.grid(column=0, row=1)

selected = IntVar()
rad1 = Radiobutton(tab3, text='ВИП', value=1, variable=selected)
rad2 = Radiobutton(tab3, text='Обычный клиент', value=2, variable=selected)
rad1.grid(column=0, row=2)
rad2.grid(column=1, row=2)

btn = Button(tab3, text="Добавить клиента", width=20, command=clin)
btn.grid(column=1, row=4)
#третье конец

#четвертое начало
def ship_chose():
    lbl_ship_fst.grid(column=0, row=1)
    txt_ship.grid(column=1, row=1)
    lbl_ship.grid(column=0, row=2)
    spin_ship.grid(column=1, row=2)

    chk.grid_remove()
    lbl_van.grid_remove()
    spin_van.grid_remove()

def van_chose():
    lbl_ship_fst.grid_remove()
    txt_ship.grid_remove()
    lbl_ship.grid_remove()
    spin_ship.grid_remove()

    chk.grid(column=0, row=1)
    lbl_van.grid(column=0, row=2)
    spin_van.grid(column=1, row=2)

def veha():
    b=[]
    if selected.get() == 1:
        vhcl = sp(spin_ship.get(), txt_ship.get())
        b.append("Корабль")
        b.append(txt_ship.get())
    else:
        b.append("Фура")
        if chk_state.get() == 1:
            vhcl = vn(spin_van.get(), True)
            b.append("С холодильником")
        else:
            vhcl = vn(spin_van.get(), False)
            b.append("Без холодильника")

    TC.add_vehicle(vhcl)
    tre.insert("", END, values=b)
    txt_ship.delete(0, END)
    spin_ship.delete(0, END)
    spin_van.delete(0, END)

selected = IntVar()
rad1 = Radiobutton(tab4, text='Корабль', value=1, variable=selected, command=ship_chose)
rad2 = Radiobutton(tab4, text='Фура', value=2, variable=selected, command=van_chose)
rad1.grid(column=0, row=0)
rad2.grid(column=1, row=0)


lbl_ship_fst = Label(tab4, text="Впишите имя корабля - ")
lbl_ship_fst.grid(column=0, row=1)
txt_ship = Entry(tab4, width=10)
txt_ship.grid(column=1, row=1)

lbl_ship = Label(tab4, text="Введите грузоподъемность корабля - ")
lbl_ship.grid(column=0, row=2)
spin_ship = Spinbox(tab4, from_=0, to=100, width=5)
spin_ship.grid(column=1, row=2)


chk_state = IntVar()

chk = Checkbutton(tab4, text='Есть холодильная камера?', variable=chk_state)
chk.grid(column=0, row=1)

lbl_van = Label(tab4, text="Введите грузоподъемность фуры - ")
lbl_van.grid(column=0, row=2)
spin_van = Spinbox(tab4, from_=0, to=100, width=5)
spin_van.grid(column=1, row=2)

btn = Button(tab4, text="Добавить транспорт", width=20, command=veha)
btn.grid(column=1, row=3)
#четвертое конец

window.mainloop()
